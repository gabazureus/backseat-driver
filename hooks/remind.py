#!/usr/bin/env python3
"""Repeat the owner-decides rule on every prompt, in every subagent, and before each commit.

It only adds text to the model's context. It never blocks, never edits, and stays silent on bad input.

    UserPromptSubmit, SubagentStart   the rule
    PreToolUse on `git commit`        the rule for commits, plus the lines limit_scan found in the staged diff
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RULE = (
    "OWNER DECIDES. The person you work for decides what their software, plan and text do. You may suggest; you may "
    "not impose. Before adding, or removing, anything they did not ask for that changes what their work does or does "
    "not do (a cap, a timeout, a block, a word filter, a disabled feature, a mandatory approval, a cut in scope, a "
    "fixed choice), ask first: what it is, why you suggest it, what they gain, what they lose. Use the AskUserQuestion "
    "tool if you have it. If you are a subagent, return the question to whoever called you. If nobody can answer now, "
    "do not add it: leave it out, finish the rest, and list it at the end as a suggestion. "
    "If the obstacle is your own (a rule, a permission, a tool you lack), say 'this is my limit' at the step where it "
    "appears, and never write it down as the owner's decision. When you cannot press the button, what changes is who "
    "presses it, not the owner's plan. "
    "End with a section 'Decisions I made without asking': one line each with the place in the code, or 'none'."
)
COMMIT = (
    "Before this commit: does it carry a decision the owner did not make (a limit added or removed, a feature switched "
    "off, scope cut)? If it does, ask first. If the owner already decided, say so in the commit message: "
    "'Decided by the owner on <date>: <what>'."
)
IS_COMMIT = re.compile(r"\bgit\b[^\n;|&]*\bcommit\b")


STAGES_TOO = re.compile(r"\bgit\b[^\n;|&]*\badd\b|\bcommit\b[^\n;|&]*\s(-[a-zA-Z]*a[a-zA-Z]*|--all)\b")
WHERE = re.compile(r"(?:^|[;&|]\s*)cd\s+(\"[^\"]+\"|'[^']+'|[^\s;&|]+)|\bgit\s+-C\s+(\"[^\"]+\"|'[^']+'|\S+)")


def repo_dir(command, cwd):
    """Follow a plain `cd dir &&` or `git -C dir`; anything fancier falls back to the session folder."""
    match = WHERE.search(command)
    if not match:
        return cwd
    path = os.path.expanduser((match.group(1) or match.group(2)).strip("\"'"))
    path = os.path.join(cwd or os.getcwd(), path)
    return path if os.path.isdir(path) else cwd


def pending_limits(command, cwd):
    """List suspicious lines. When the same command also stages files, the index is not ready: read the worktree."""
    try:
        import limit_scan
        cwd, unread = repo_dir(command, cwd), []
        if STAGES_TOO.search(command):
            found = limit_scan.worktree_limits(cwd, unread)
        else:
            found = limit_scan.scan_diff(limit_scan.git_diff(["--cached"], cwd=cwd), unread)
        note = "\n" + limit_scan.unread_note(unread) if unread else ""
        if found:
            return ("\nAdded lines that look like a limit and carry no limit: tag. The scanner reads text, not intent, "
                    "so some may be harmless:\n" + limit_scan.report(found) + note)
        return note
    except Exception:
        return "\nThe limit scan could not run here, so this is not an all-clear."


def respond(event):
    name = event.get("hook_event_name")
    if name in ("UserPromptSubmit", "SubagentStart"):
        text = RULE
    elif name == "PreToolUse":
        command = str((event.get("tool_input") or {}).get("command", ""))
        if not IS_COMMIT.search(command):
            return None
        text = COMMIT + pending_limits(command, event.get("cwd"))
    else:
        return None
    return {"hookSpecificOutput": {"hookEventName": name, "additionalContext": text}}


if __name__ == "__main__":
    try:
        out = respond(json.load(sys.stdin))
    except Exception:
        out = None
    if out:
        print(json.dumps(out))
