#!/usr/bin/env python3
"""Look for private information in the files and in the whole git history.

    python3 tools/anonymity.py                                generic checks only (this is what CI runs)
    python3 tools/anonymity.py --terms ~/private/terms.txt    also search a private list, one term per line

The private list is never committed. A term matches as a whole word, in any case; a line that starts with `re:` is a
regular expression. Matches of private terms are printed by line number of the list, not by their text, so the output
of this script can be shared. It scans files, file names, every version of every file in every commit, commit messages
and author names. It cannot recognise a description that identifies someone without using a listed word.
"""
import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GENERIC = [
    ("home path", re.compile(r"(/Users/|/home/|C:\\Users\\)(?!runner\b)[A-Za-z0-9._-]+")),
    ("e-mail address", re.compile(r"\b(?!(?<=\\)[nt]@)[\w.+-]+@(?!example\.|users\.noreply\.github\.com|anthropic\.com)"
                                  r"[\w-]+(\.[\w-]+)*\.(?!invalid\b)[a-z]{2,}\b", re.I)),
    # Four single digits (6.1.2.1) is a section number far more often than an address, and is let through.
    ("IP address", re.compile(r"\b(?!127\.0\.0\.1\b|0\.0\.0\.0\b|(\d\.){3}\d\b)(\d{1,3}\.){3}\d{1,3}\b")),
    ("long identifier", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\btoolu_\w+", re.I)),
    ("possible secret", re.compile(r"\b(sk|pk|ghp|gho|xox[abp]|AKIA|AIza)[-_]?[A-Za-z0-9_-]{16,}|BEGIN [A-Z ]*PRIVATE KEY")),
    ("money with a currency sign", re.compile(r"\b[A-Z]{1,2}\$\s?\d")),
    ("character outside ASCII", re.compile(r"[^\x00-\x7f]")),
]


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout


def load_terms(path):
    rules = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if line and not line.startswith("#"):
            body = line[3:] if line.startswith("re:") else r"(?<![A-Za-z0-9])" + re.escape(line) + r"(?![A-Za-z0-9])"
            rules.append((f"private term, line {number} of the list", re.compile(body, re.I)))
    return rules


def sources():
    """Yield (where, text) for everything a reader of the published repository can see."""
    listing = git("ls-files", "-z", "--cached", "--others", "--exclude-standard").decode().split("\0")
    for name in sorted(set(filter(None, listing))):
        yield "file name", name
        path = ROOT / name
        if path.is_file():
            yield name, path.read_bytes().decode("utf-8", "surrogateescape")
    seen = set()
    for line in git("rev-list", "--all", "--objects").decode().splitlines():
        sha, _, name = line.partition(" ")
        if name and sha not in seen:
            seen.add(sha)
            yield "file name in history", name
            if git("cat-file", "-t", sha).strip() == b"blob":
                yield f"history {sha[:8]} {name}", git("cat-file", "blob", sha).decode("utf-8", "surrogateescape")
    for entry in git("log", "--all", "--format=%h%x00%an%x00%ae%x00%cn%x00%ce%x00%B%x01").decode().split("\x01"):
        if entry.strip():
            yield f"commit {entry.strip()[:7]}", entry.replace("\0", "\n")
    for ref in git("for-each-ref", "--format=%(refname:short)").decode().split():
        yield "branch or tag name", ref


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--terms", type=pathlib.Path)
    p.add_argument("--show", action="store_true", help="print the matching text (do not share that output)")
    a = p.parse_args()
    private = load_terms(a.terms.expanduser()) if a.terms else []
    hits = count = 0
    for where, text in sources():
        count += 1
        for number, line in enumerate(text.splitlines(), 1):
            for label, rule in GENERIC + private:
                match = rule.search(line)
                if match:
                    hits += 1
                    print(f"{where}:{number}  {label}" + (f"  -> {match.group(0)!r}" if a.show else ""))
    print(f"{count} items scanned, {len(private)} private terms, {hits} hit(s).")
    if not a.terms:
        print("Generic checks only: names of people, clients and products were not checked.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
