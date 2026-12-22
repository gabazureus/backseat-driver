#!/usr/bin/env python3
"""Install or remove the hooks and skills by hand, without the plugin system.

    python3 hooks/install.py --project .        this project only (.claude/ in that folder)
    python3 hooks/install.py --user             every project on this machine (~/.claude/)
    python3 hooks/install.py --project . --uninstall

It prints the exact change to settings.json and waits for a yes. Options:
    --without remind|commit|disclose    leave a hook out (repeatable)
    --no-skills                         hooks only
    --yes                               do not ask (for scripts)

Safety: settings.json is parsed first and left alone if it is not valid JSON; a backup is written next to it;
the new file replaces the old one in a single step; entries that are not ours are never touched. Uninstall
removes our entries and deletes only files identical to the ones shipped here. An installed hook that differs from the
shipped one is copied next to itself before it is replaced, and the plan says so.
"""
import argparse
import difflib
import filecmp
import json
import os
import pathlib
import shutil
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
SKILLS = HERE.parent / "skills"
FILES = ["limit_scan.py", "remind.py", "disclose.py"]
MARK = "hooks/backseat-driver/"


def entry(folder, script, seconds):
    return {"type": "command", "command": "python3", "args": [f"{folder}/{script}"], "timeout": seconds}


def wanted(folder, without):
    plan = []
    if "remind" not in without:
        plan += [(e, {"hooks": [entry(folder, "remind.py", 10)]}) for e in ("UserPromptSubmit", "SubagentStart")]
    if "commit" not in without:
        plan.append(("PreToolUse", {"matcher": "Bash", "hooks": [entry(folder, "remind.py", 30)]}))
    if "disclose" not in without:
        plan.append(("Stop", {"hooks": [entry(folder, "disclose.py", 30)]}))
    return plan


def is_ours(hook):
    return any(MARK in str(part) for part in [hook.get("command", "")] + list(hook.get("args") or []))


def strip_ours(settings):
    out = json.loads(json.dumps(settings))
    hooks = out.get("hooks", {})
    for event in list(hooks):
        groups = []
        for group in hooks[event]:
            kept = [h for h in group.get("hooks", []) if not is_ours(h)]
            if kept or not group.get("hooks"):
                groups.append({**group, "hooks": kept} if "hooks" in group else group)
        if groups:
            hooks[event] = groups
        else:
            del hooks[event]
    if "hooks" in out and not hooks:
        del out["hooks"]
    return out


def add_ours(settings, plan):
    out = strip_ours(settings)
    for event, group in plan:
        out.setdefault("hooks", {}).setdefault(event, []).append(group)
    return out


def dump(settings):
    return json.dumps(settings, indent=2, ensure_ascii=False) + "\n"


def write_atomically(path, text):
    target = pathlib.Path(os.path.realpath(path))
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        backup = target.with_name(f"{target.name}.before-backseat-driver-{time.strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(target, backup)
        print(f"Backup: {backup}")
    fd, tmp = tempfile.mkstemp(dir=target.parent, prefix=target.name)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(text)
    if target.exists():
        shutil.copymode(target, tmp)
    os.replace(tmp, target)


def shipped_skills():
    return sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()) if SKILLS.is_dir() else []


def same_tree(a, b):
    c = filecmp.dircmp(a, b)
    return not (c.left_only or c.right_only or c.funny_files) and \
        not filecmp.cmpfiles(a, b, c.common_files, shallow=False)[1] and \
        all(same_tree(a / d, b / d) for d in c.common_dirs)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    where = p.add_mutually_exclusive_group(required=True)
    where.add_argument("--project", type=pathlib.Path)
    where.add_argument("--user", action="store_true")
    p.add_argument("--without", action="append", default=[], choices=["remind", "commit", "disclose"])
    p.add_argument("--no-skills", action="store_true")
    p.add_argument("--uninstall", action="store_true")
    p.add_argument("--yes", action="store_true")
    a = p.parse_args(argv)

    if a.user:
        base = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
        folder = str(base / "hooks" / "backseat-driver")
    else:
        base = a.project.resolve() / ".claude"
        folder = "${CLAUDE_PROJECT_DIR}/.claude/hooks/backseat-driver"
    settings_path, code_dir = base / "settings.json", base / "hooks" / "backseat-driver"

    before = settings_path.read_text(encoding="utf-8") if settings_path.exists() else ""
    try:
        current = json.loads(before) if before.strip() else {}
        if not isinstance(current, dict):
            raise ValueError("not a JSON object")
    except ValueError as err:
        print(f"{settings_path} is not valid JSON ({err}). Nothing was changed.")
        return 1

    new = strip_ours(current) if a.uninstall else add_ours(current, wanted(folder, a.without))
    skills = [] if a.no_skills else shipped_skills()
    print(f"Settings file: {settings_path}\n")
    print("".join(difflib.unified_diff(dump(current).splitlines(True), dump(new).splitlines(True),
                                       "settings.json (now)", "settings.json (after)")) or "(settings: no change)\n")
    verb = "Remove" if a.uninstall else "Copy"
    print(f"{verb} hooks: {code_dir}")
    differs = [] if a.uninstall else [code_dir / n for n in FILES if (code_dir / n).exists()
                                      and not filecmp.cmp(code_dir / n, HERE / n, shallow=False)]
    for f in differs:
        print(f"  {f.name} there is not the one shipped here (edited, or another version). "
              "It will be replaced and a copy kept.")
    for s in skills:
        print(f"{verb} skill: {base / 'skills' / s.name}")
    if not a.yes and input("\nApply this change? [y/N] ").strip().lower() not in ("y", "yes"):
        print("Nothing was changed.")
        return 0

    if a.uninstall:
        if new != current:
            write_atomically(settings_path, dump(new))
        for name in FILES:
            f = code_dir / name
            if f.exists() and filecmp.cmp(f, HERE / name, shallow=False):
                f.unlink()
            elif f.exists():
                print(f"Kept, it was edited: {f}")
        shutil.rmtree(code_dir / "__pycache__", ignore_errors=True)
        if code_dir.is_dir() and not any(code_dir.iterdir()):
            code_dir.rmdir()
        for s in skills:
            d = base / "skills" / s.name
            if d.is_dir() and same_tree(s, d):
                shutil.rmtree(d)
            elif d.exists():
                print(f"Kept, it was edited or is not ours: {d}")
        print("Removed.")
        return 0

    code_dir.mkdir(parents=True, exist_ok=True)
    for f in differs:
        copy = f.with_name(f"{f.name}.before-{time.strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(f, copy)
        print(f"Kept a copy: {copy}")
    for name in FILES:
        shutil.copy2(HERE / name, code_dir / name)
    for s in skills:
        d = base / "skills" / s.name
        if d.exists() and not same_tree(s, d):
            print(f"Skipped, a different skill with this name is already there: {d}")
        elif not d.exists():
            shutil.copytree(s, d)
    if new != current:
        write_atomically(settings_path, dump(new))
    print("Installed. New sessions pick it up; /hooks lists what is active.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
