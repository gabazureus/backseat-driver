#!/usr/bin/env python3
"""Stop hook: if this turn wrote something that looks like a limit and the closing message does not say so,
send the model back once to disclose it.

It asks for a sentence, not for a rollback, and it never does it twice in a row. When it cannot check, it lets the
turn end and shows the user one line that says so. What it checks is that a disclosure exists; it cannot check that it is true.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import limit_scan  # noqa: E402

DISCLOSED = re.compile(
    r"without asking|did(n't| not) ask|my (own )?limit|unasked|"
    r"sem perguntar|limite (e |\u00e9 )?meu|sin preguntar|sans demander", re.I)


def is_prompt(entry):
    """True for a message a person typed, as opposed to a tool result."""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return False
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        return True
    return isinstance(content, list) and any(
        isinstance(c, dict) and c.get("type") == "text" for c in content)


def tool_uses(path):
    """Tool calls made since the last typed prompt."""
    calls = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if is_prompt(entry):
                calls = []
            content = (entry.get("message") or {}).get("content")
            if entry.get("type") == "assistant" and isinstance(content, list):
                calls += [c for c in content if isinstance(c, dict) and c.get("type") == "tool_use"]
    return calls


def written_lines(call):
    """(path, new lines) that a tool call wrote. Shell heredocs count; other shell writes are not seen."""
    name, data = call.get("name"), call.get("input") or {}
    path = str(data.get("file_path") or data.get("notebook_path") or "")
    if name == "Write":
        return path, str(data.get("content", "")).splitlines()
    if name == "NotebookEdit":
        return path, str(data.get("new_source", "")).splitlines()
    if name == "Edit":
        old = set(str(data.get("old_string", "")).splitlines())
        return path, [x for x in str(data.get("new_string", "")).splitlines() if x not in old]
    if name == "Bash" and "<<" in str(data.get("command", "")):
        return "(shell)", str(data["command"]).splitlines()
    return path, []


def respond(event):
    if event.get("hook_event_name") != "Stop" or event.get("stop_hook_active"):
        return None
    if DISCLOSED.search(str(event.get("last_assistant_message") or "")):
        return None
    found = []
    for call in tool_uses(event["transcript_path"]):
        path, lines = written_lines(call)
        found += limit_scan.scan_lines(path, list(enumerate(lines, 1)))
    if not found:
        return None
    listing = "\n".join(f"  {f['file']}  [{f['kind']}]  {f['text']}" for f in found[:12])
    if len(found) > 12:
        listing += f"\n  ... and {len(found) - 12} more"
    return {"decision": "block", "reason": (
        "This turn wrote lines that look like limits, and your closing message does not mention any. For each one: "
        "did the owner ask for it? Add a short section 'Decisions I made without asking' that names the ones they "
        "did not ask for, where they are, and how to change them, or says 'none' if all were requested or harmless. "
        "Do not remove or add anything now.\n" + listing)}


if __name__ == "__main__":
    event = out = None
    try:
        event = json.load(sys.stdin)
        out = respond(event)
    except Exception as err:
        if isinstance(event, dict) and event.get("transcript_path"):
            out = {"systemMessage": f"backseat-driver: could not check this turn for undisclosed limits "
                                    f"({type(err).__name__}). This is not an all-clear."}
    if out:
        print(json.dumps(out))
