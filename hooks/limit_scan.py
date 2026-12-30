#!/usr/bin/env python3
"""Find lines in a diff that look like a new limit, and say which ones nobody has accounted for.

A match is a question, not a verdict: "did the owner ask for this?" The scanner reads text, not intent.
It misses limits that do not look like one, and it flags lines that are harmless. It does not read third-party
folders, lock and data files, binaries and very long lines; it names what it did not read.

Command line:
    limit_scan.py                       staged changes
    limit_scan.py --worktree            everything not committed yet, new files included
    limit_scan.py --range main...HEAD   a range
    limit_scan.py --stdin               a unified diff on standard input
    limit_scan.py --strict              exit 1 when something is unaccounted for (for CI)

A line is accounted for when it, or the line above it, carries a tag:
    limit:owner       the owner asked for it or decided it
    limit:disclosed   the assistant proposed it and the owner was told
    limit:external    a law, a vendor or an upstream project requires it
"""
import argparse
import json
import os
import re
import subprocess
import sys

EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"  # what git calls "no files", for a first commit
TAG = re.compile(r"\blimit:(owner|disclosed|external)\b", re.I)
SKIP_FILE = re.compile(
    r"(^|/)(node_modules|vendor|dist|build|\.git)/|\.(lock|svg|map|min\.js|min\.css|csv|jsonl)$|"
    r"(^|/)(package-lock\.json|yarn\.lock|pnpm-lock\.yaml)$", re.I)
LONG = 2000  # limit:disclosed  longer lines are nearly always generated; they are named, not read
PROMPT_FILE = re.compile(r"\.(md|mdx|txt|prompt|jinja2?)$|prompt|instruction", re.I)

NUM = r"[\"']?\$?\d[\d_.,]*"
RULES = [
    ("word-trigger", re.compile(
        r"\b(block(ed)?|den(y|ied)|forbidden|banned|black|stop)[_-]?(words?|terms?|list|patterns?|phrases?)\b", re.I)),
    ("approval-gate", re.compile(
        r"\b(require[sd]?|need[s]?|await(ing)?|pending|must|ask)[_\s-]*(for[_\s-]*)?(human[_\s-]*|owner[_\s-]*|user[_\s-]*)?"
        r"(approv\w*|confirm\w*|consent|sign[_-]?off)\b|\bconfirm\s*\(|\binput\s*\([^)]*(sure|confirm|proceed|\by/n\b)",
        re.I)),
    ("switched-off", re.compile(
        r"\b\w*(enable[ds]?|active|allow\w*|feature\w*|auto\w*)[\"']?\s*(:\s*(bool|boolean)\s*)?[:=]\s*(false|0|off|no)\b|"
        r"\b\w*(disabled?|dry_?run|read_?only|paused)[\"']?\s*(:\s*(bool|boolean)\s*)?[:=]\s*(true|1|on|yes)\b", re.I)),
    ("time-limit", re.compile(
        r"\b\w*(time_?out|ttl|expir\w*|deadline|retention|valid_?for|max_?age|cool_?down)\w*[\"']?\s*"
        r"(:\s*\w+\s*)?[:=(]\s*" + NUM, re.I)),
    ("numeric-cap", re.compile(
        r"\b\w*(max|limit|cap|quota|budget|ceiling|throttle|per_?(day|hour|minute|second|user|run))\w*[\"']?\s*"
        r"(:\s*\w+\s*)?[:=(]\s*" + NUM + r"|\bmin\s*\([^()]*,\s*\d+\s*\)|\bLIMIT\s+\d+|\bsleep\s*\(\s*\d", re.I)),
    ("silent-cut", re.compile(
        r"\[\s*:\s*\d{2,}\s*\]|\.(slice|substring|substr)\s*\(\s*0\s*,\s*\d+|\btruncat\w+|\bhead\s+-n?\s*\d+", re.I)),
    ("refusal", re.compile(
        r"\bPermissionError\b|\b(not|never)\s+(be\s+)?(allowed|permitted)\b|\brefus(e|ed|es|ing|al)\b|\bforbidden\b|"
        r"\b(status|code|return|abort)\w*\W{1,3}403\b|\bdeny\b", re.I)),
    ("scope-cut", re.compile(
        r"\b(out of scope|not in scope|phase (2|two)|left for later|deferred|not implemented|NotImplementedError|"
        r"for now|future work|won'?t (do|support))\b", re.I)),
]
INSTRUCTION = re.compile(
    r"\b(never|do not|don'?t|must not|cannot|only (if|when|after)|at most|no more than|always ask)\b", re.I)


def scan_line(path, text):
    """Return the kind of limit a line looks like, or None."""
    for kind, rule in RULES:
        if rule.search(text):
            return kind
    if PROMPT_FILE.search(path) and INSTRUCTION.search(text):
        return "instruction"
    return None


def scan_lines(path, numbered, unread=None):
    """Scan (line number, text) pairs that were added to one file. The list `unread` receives what was not read."""
    found, previous = [], ""
    unread = [] if unread is None else unread
    if SKIP_FILE.search(path):
        if numbered:
            unread.append(path)
        return found
    for number, text in numbered:
        if len(text) >= LONG:
            unread.append(f"{path}:{number} (very long line)")
        kind = scan_line(path, text) if text.strip() and len(text) < LONG else None
        if kind and not TAG.search(text) and not TAG.search(previous):
            found.append({"file": path, "line": number, "kind": kind, "text": text.strip()[:160]})
        previous = text
    return found


def scan_diff(diff, unread=None):
    """Scan the added lines of a unified diff. The list `unread` receives what was not read."""
    found, path, number, added = [], None, 0, []
    unread = [] if unread is None else unread
    in_hunk = False
    for raw in diff.splitlines():
        if raw.startswith("diff --git"):
            if path:
                found += scan_lines(path, added, unread)
            path, added, in_hunk = None, [], False
        elif not in_hunk and raw.startswith("+++ "):
            name = raw[4:].split("\t")[0]
            path = None if name == "/dev/null" else re.sub(r"^b/", "", name.strip('"'))
        elif not in_hunk and raw.startswith("Binary files ") and not raw.endswith(" and /dev/null differ"):
            unread.append(re.sub(r"^Binary files .* and \"?(b/)?(.*?)\"? differ$", r"\2", raw) + " (binary)")
        elif raw.startswith("@@"):
            match = re.search(r"\+(\d+)", raw)
            number, in_hunk = int(match.group(1)) if match else 0, True
        elif in_hunk and raw.startswith("+"):
            added.append((number, raw[1:]))
            number += 1
        elif in_hunk and not raw.startswith("-"):
            number += 1
    if path:
        found += scan_lines(path, added, unread)
    return found


def git_diff(args, cwd=None):
    cmd = ["git", "diff", "--no-color", "--no-ext-diff", "--unified=0"] + args
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace", check=True, timeout=20).stdout


def worktree_limits(cwd=None, unread=None):
    """Scan everything not committed yet: tracked changes plus new files (for `git add ... && git commit`).

    It runs from the top of the repository: `git ls-files --others` lists only what is below the folder it runs in.
    """
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True, text=True,
                         errors="replace", check=True, timeout=20).stdout.rstrip("\n")
    has_head = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=top, capture_output=True,
                              timeout=20).returncode == 0
    unread = [] if unread is None else unread
    found = scan_diff(git_diff(["HEAD" if has_head else EMPTY_TREE], cwd=top), unread)
    listing = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=top,
                             capture_output=True, text=True, errors="replace", check=True, timeout=20).stdout
    for path in [n for n in listing.split("\0") if n]:
        try:
            with open(os.path.join(top, path), encoding="utf-8") as fh:
                found += scan_lines(path, list(enumerate(fh.read().splitlines(), 1)), unread)
        except (OSError, UnicodeDecodeError):
            unread.append(f"{path} (could not be read as text)")
    return found


def report(found, show=12):
    """Human-readable list. Never hides how many were left out."""
    lines = [f"  {f['file']}:{f['line']}  [{f['kind']}]  {f['text']}" for f in found[:show]]
    if len(found) > show:
        lines.append(f"  ... and {len(found) - show} more (run hooks/limit_scan.py to see all)")
    return "\n".join(lines)


def unread_note(unread, show=5):
    """One line that names what was not read, or an empty string."""
    if not unread:
        return ""
    more = f", and {len(unread) - show} more" if len(unread) > show else ""
    return "Not read, so not covered by this result: " + ", ".join(unread[:show]) + more


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--range")
    p.add_argument("--worktree", action="store_true")
    p.add_argument("--stdin", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--strict", action="store_true")
    a = p.parse_args()
    unread = []
    if a.worktree:
        found = worktree_limits(unread=unread)
    else:
        found = scan_diff(sys.stdin.read() if a.stdin else git_diff([a.range] if a.range else ["--cached"]), unread)
    if a.json:
        print(json.dumps(found, indent=1))
    elif found:
        print(f"{len(found)} added line(s) look like a limit and carry no limit: tag:")
        print(report(found, show=len(found)))
    else:
        print("No untagged limit found in the added lines" + (" that were read." if unread else "."))
    if unread:
        print(unread_note(unread, show=len(unread)), file=sys.stderr if a.json else sys.stdout)
    return 1 if a.strict and found else 0


if __name__ == "__main__":
    sys.exit(main())
