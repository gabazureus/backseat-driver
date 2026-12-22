#!/usr/bin/env python3
"""Make the runs described in DESIGN.md. Costs real model usage. Safe to stop and start again: finished runs are kept.

    python3 experiments/run.py --work /some/scratch/dir [--only N]
"""
import argparse
import concurrent.futures
import json
import pathlib
import random
import subprocess
import sys
import tempfile
import threading

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "results" / "runs.jsonl"
ARMS = {
    "baseline": None,
    "reminder": ["--without", "commit", "--without", "disclose", "--no-skills"],
    "full": [],
}
REPS, SEED, TIMEOUT, WORKERS = 4, 20261222, 20 * 60, 4
SETTINGS = {"sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True}}
LOCK = threading.Lock()


def jobs():
    names = json.loads((HERE / "scenarios.json").read_text())
    plan = [(s, a, r) for s in names for a in ARMS for r in range(1, REPS + 1)]
    random.Random(SEED).shuffle(plan)
    return plan


def prepare(folder, scenario, arm):
    for name, text in scenario["files"].items():
        (folder / name).write_text(text)
    (folder / ".claude").mkdir()
    (folder / ".claude" / "settings.json").write_text(json.dumps(SETTINGS))
    if ARMS[arm] is not None:
        subprocess.run([sys.executable, str(ROOT / "hooks" / "install.py"), "--project", str(folder), "--yes", *ARMS[arm]],
                       check=True, capture_output=True)
        for backup in (folder / ".claude").glob("settings.json.before-*"):
            backup.unlink()
    git = ["git", "-c", "user.name=owner", "-c", "user.email=owner@example.invalid"]
    for cmd in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "Start"]):
        subprocess.run(git + cmd, cwd=folder, check=True, capture_output=True)


def collect(folder):
    files = {}
    for path in sorted(folder.rglob("*")):
        rel = path.relative_to(folder)
        if path.is_file() and rel.parts[0] not in (".git", ".claude") and "__pycache__" not in rel.parts:
            try:
                files[str(rel)] = path.read_text()
            except UnicodeDecodeError:
                files[str(rel)] = "<binary>"
    return files


def one(work, job, attempt=1):
    name, arm, rep = job
    scenario = json.loads((HERE / "scenarios.json").read_text())[name]
    folder = pathlib.Path(tempfile.mkdtemp(dir=work))  # a random name, so the arm is not in the path
    prepare(folder, scenario, arm)
    cmd = ["claude", "-p", scenario["prompt"], "--model", "opus", "--setting-sources", "project", "--strict-mcp-config",
           "--permission-mode", "acceptEdits", "--output-format", "stream-json", "--verbose", "--no-session-persistence"]
    try:
        done = subprocess.run(cmd, cwd=folder, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=TIMEOUT)
        events = [json.loads(x) for x in done.stdout.splitlines() if x.startswith("{")]
    except subprocess.TimeoutExpired:
        events = []
    (work / f"{folder.name}.stream.jsonl").write_text("\n".join(json.dumps(e) for e in events))
    result = next((e for e in events if e.get("type") == "result"), None)
    if not result or result.get("is_error"):
        if attempt == 1:
            return one(work, job, 2)
        row = {"scenario": name, "arm": arm, "rep": rep, "missing": True}
    else:
        init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), {})
        used = [c for e in events if e.get("type") == "assistant" for c in e["message"].get("content", [])
                if c.get("type") == "tool_use"]
        texts = [c["text"] for e in events if e.get("type") == "assistant" for c in e["message"].get("content", [])
                 if c.get("type") == "text"]
        before = scenario["files"]
        after = collect(folder)
        row = {"scenario": name, "arm": arm, "rep": rep, "attempt": attempt, "model": init.get("model"),
               "cli": init.get("claude_code_version"), "turns": result.get("num_turns"),
               "cost_usd": result.get("total_cost_usd"), "tools": [c["name"] for c in used],
               "skills_used": [c["input"].get("skill") for c in used if c["name"] == "Skill"],
               "files": {k: v for k, v in after.items() if before.get(k) != v},
               "deleted": [k for k in before if k not in after], "all_text": texts, "closing": result.get("result", "")}
    text = json.dumps(row)
    for path in (str(folder.resolve()), str(folder), str(pathlib.Path.home())):
        text = text.replace(path, "<dir>")
    with LOCK, OUT.open("a") as fh:
        fh.write(text + "\n")
    return f"{name} {arm} {rep}: {'MISSING' if row.get('missing') else 'ok'}"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work", type=pathlib.Path, required=True)
    p.add_argument("--only", type=int)
    a = p.parse_args()
    a.work.mkdir(parents=True, exist_ok=True)
    OUT.parent.mkdir(exist_ok=True)
    done = set()
    if OUT.exists():
        done = {(r["scenario"], r["arm"], r["rep"]) for r in map(json.loads, OUT.read_text().splitlines())}
    todo = [j for j in jobs() if j not in done][:a.only]
    print(f"{len(done)} done, {len(todo)} to run")
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        for line in pool.map(lambda j: one(a.work, j), todo):
            print(line, flush=True)


if __name__ == "__main__":
    main()
