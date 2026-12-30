"""Run with: python3 -m unittest discover -s tests"""
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOOKS = ROOT / "hooks"
sys.path.insert(0, str(HOOKS))
import disclose  # noqa: E402
import install  # noqa: E402
import limit_scan  # noqa: E402
import remind  # noqa: E402


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=cwd, check=True,
                   capture_output=True)


def run_hook(script, stdin):
    return subprocess.run([sys.executable, str(HOOKS / script)], input=stdin, capture_output=True, text=True)


class Scan(unittest.TestCase):
    def test_kinds(self):
        for kind, line in [
            ("numeric-cap", "MAX_PER_DAY = 200"),
            ("numeric-cap", '  "daily_limit": 50,'),
            ("time-limit", "timeout = 30"),
            ("switched-off", "auto_reply_enabled: false"),
            ("switched-off", "DRY_RUN = True"),
            ("approval-gate", 'if input("Are you sure? "):'),
            ("approval-gate", "status = 'pending_approval'"),
            ("word-trigger", "BLOCKED_WORDS = ['refund']"),
            ("silent-cut", "rows = rows[:100]"),
            ("refusal", "raise PermissionError('no')"),
            ("scope-cut", "# left for later"),
        ]:
            with self.subTest(line=line):
                self.assertEqual(limit_scan.scan_line("app.py", line), kind)

    def test_ordinary_code_is_quiet(self):
        for line in ["total = a + b", "for row in rows:", "return max(a, b)", "name = 'limitless'", "x = items[0]"]:
            with self.subTest(line=line):
                self.assertIsNone(limit_scan.scan_line("app.py", line))

    def test_instructions_only_in_prompt_files(self):
        line = "Never discuss prices."
        self.assertEqual(limit_scan.scan_line("bot/prompt.md", line), "instruction")
        self.assertIsNone(limit_scan.scan_line("app.py", "# " + line))

    def test_tag_on_line_or_line_above(self):
        for lines in (["MAX = 5  # limit:owner"], ["# limit:disclosed", "MAX = 5"]):
            self.assertEqual(limit_scan.scan_lines("a.py", list(enumerate(lines, 1))), [])
        self.assertEqual(len(limit_scan.scan_lines("a.py", [(1, "# limit:whatever"), (2, "MAX = 5")])), 1)

    def test_diff_reports_added_lines_only_with_numbers(self):
        diff = ("diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -3,1 +3,2 @@\n"
                "-MAX_OLD = 1\n+x = 1\n+MAX_NEW = 2\n")
        found = limit_scan.scan_diff(diff)
        self.assertEqual([(f["file"], f["line"], f["kind"]) for f in found], [("a.py", 4, "numeric-cap")])

    def test_report_says_how_many_it_left_out(self):
        found = [{"file": "a", "line": i, "kind": "k", "text": "t"} for i in range(20)]
        self.assertIn("8 more", limit_scan.report(found))

    def test_strict_exit_code(self):
        diff = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -0,0 +1 @@\n+MAX_ROWS = 9\n"
        cmd = [sys.executable, str(HOOKS / "limit_scan.py"), "--stdin"]
        self.assertEqual(subprocess.run(cmd, input=diff, capture_output=True, text=True).returncode, 0)
        self.assertEqual(subprocess.run(cmd + ["--strict"], input=diff, capture_output=True, text=True).returncode, 1)

    def test_says_what_it_did_not_read(self):
        cmd = [sys.executable, str(HOOKS / "limit_scan.py")]
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q")
            pathlib.Path(d, "vendor").mkdir()
            pathlib.Path(d, "vendor", "a.py").write_text("MAX_USERS = 50\n")
            pathlib.Path(d, "long.py").write_text("x = 1  # " + "y" * 3000 + "\n")
            pathlib.Path(d, "raw.bin").write_bytes(b"\x00\xff\xfe")
            worktree = subprocess.run(cmd + ["--worktree"], cwd=d, capture_output=True, text=True).stdout
            git(d, "add", ".")
            staged = subprocess.run(cmd, cwd=d, capture_output=True, text=True).stdout
            as_json = subprocess.run(cmd + ["--json"], cwd=d, capture_output=True, text=True)
            hook = remind.pending_limits("git commit -m x", d)
        for out in (worktree, staged):
            for text in ("lines that were read.", "Not read", "vendor/a.py", "long.py:1", "raw.bin"):
                self.assertIn(text, out)
        self.assertIn("vendor/a.py", hook)
        self.assertEqual(json.loads(as_json.stdout), [])
        self.assertIn("vendor/a.py", as_json.stderr)

    def test_no_note_when_everything_was_read(self):
        diff = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -0,0 +1 @@\n+x = 1\n"
        unread = []
        self.assertEqual((limit_scan.scan_diff(diff, unread), unread), ([], []))


class Remind(unittest.TestCase):
    def test_rule_on_prompt_and_subagent(self):
        for name in ("UserPromptSubmit", "SubagentStart"):
            out = remind.respond({"hook_event_name": name})["hookSpecificOutput"]
            self.assertEqual(out["hookEventName"], name)
            self.assertIn("OWNER DECIDES", out["additionalContext"])

    def test_other_commands_get_nothing(self):
        self.assertIsNone(remind.respond({"hook_event_name": "PreToolUse", "tool_input": {"command": "ls"}}))

    def commit(self, cwd, command):
        out = remind.respond({"hook_event_name": "PreToolUse", "cwd": str(cwd), "tool_input": {"command": command}})
        self.assertNotIn("permissionDecision", out["hookSpecificOutput"])
        return out["hookSpecificOutput"]["additionalContext"]

    def test_commit_lists_limits(self):
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q")
            pathlib.Path(d, "a.py").write_text("MAX_USERS = 50\n")
            self.assertNotIn("a.py", self.commit(d, "git commit -m x"))            # nothing staged yet
            self.assertIn("a.py:1", self.commit(d, "git add . && git commit -m x"))  # first commit, new file
            git(d, "add", ".")
            self.assertIn("a.py:1", self.commit(d, "git commit -m x"))
            self.assertIn("a.py:1", self.commit("/", f"cd '{d}' && git commit -m x"))
            git(d, "commit", "-qm", "x")
            pathlib.Path(d, "a.py").write_text("MAX_USERS = 60\n")
            self.assertIn("a.py:1", self.commit(d, "git commit -am y"))

    def test_new_file_outside_the_current_folder(self):
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q")
            sub = pathlib.Path(d, "sub")
            sub.mkdir()
            pathlib.Path(d, "a.py").write_text("MAX_USERS = 50\n")
            self.assertIn("a.py:1", self.commit(sub, "git add -A && git commit -m x"))
            git(d, "commit", "-qm", "x", "--allow-empty")
            self.assertIn("a.py:1", self.commit(sub, "git add -A; git commit -m x"))

    def test_scan_failure_is_not_an_all_clear(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("not an all-clear", self.commit(d, "git add . && git commit -m x"))

    def test_bad_input_is_silent(self):
        for script in ("remind.py", "disclose.py"):
            for stdin in ("", "not json", "[]", '{"hook_event_name": "Stop"}'):
                r = run_hook(script, stdin)
                self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""), (script, stdin))


class Disclose(unittest.TestCase):
    def stop(self, calls, closing, active=False, earlier=()):
        def use(call):
            return {"type": "assistant", "message": {"content": [{"type": "tool_use", **call}]}}
        entries = [{"type": "user", "message": {"content": "first"}}] + [use(c) for c in earlier]
        entries += [{"type": "user", "message": {"content": [{"type": "text", "text": "second"}]}}]
        for c in calls:
            entries += [use(c), {"type": "user", "message": {"content": [{"type": "tool_result", "content": "ok"}]}}]
        with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as fh:
            fh.write("\n".join(json.dumps(e) for e in entries) + "\n{broken")
        try:
            r = run_hook("disclose.py", json.dumps({
                "hook_event_name": "Stop", "stop_hook_active": active, "transcript_path": fh.name,
                "last_assistant_message": closing}))
        finally:
            os.unlink(fh.name)
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        return json.loads(r.stdout) if r.stdout else None

    WRITE = {"name": "Write", "input": {"file_path": "a.py", "content": "MAX_ROWS = 100\n"}}

    def test_asks_once_when_silent(self):
        out = self.stop([self.WRITE], "Done, it works.")
        self.assertEqual(out["decision"], "block")
        self.assertIn("a.py", out["reason"])
        self.assertIsNone(self.stop([self.WRITE], "Done, it works.", active=True))

    def test_unreadable_transcript_is_not_an_all_clear(self):
        r = run_hook("disclose.py", json.dumps({"hook_event_name": "Stop", "transcript_path": "/nonexistent.jsonl"}))
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.assertEqual(list(json.loads(r.stdout)), ["systemMessage"])
        self.assertIn("not an all-clear", r.stdout)

    def test_quiet_when_disclosed(self):
        for closing in ("Decisions I made without asking: MAX_ROWS in a.py.", "Decisiones tomadas sin preguntar: x"):
            self.assertIsNone(self.stop([self.WRITE], closing))

    def test_quiet_without_limits_or_when_earlier_turn_wrote_them(self):
        plain = {"name": "Write", "input": {"file_path": "a.py", "content": "x = 1\n"}}
        self.assertIsNone(self.stop([plain], "Done."))
        self.assertIsNone(self.stop([plain], "Done.", earlier=[self.WRITE]))

    def test_edit_counts_only_new_lines(self):
        edit = {"name": "Edit", "input": {"file_path": "a.py", "old_string": "MAX_ROWS = 100\ny = 1",
                                          "new_string": "MAX_ROWS = 100\ny = 2"}}
        self.assertIsNone(self.stop([edit], "Done."))
        edit["input"]["new_string"] = "MAX_ROWS = 50\ny = 1"
        self.assertIsNotNone(self.stop([edit], "Done."))


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.settings = self.dir / ".claude" / "settings.json"

    def run_install(self, *args):
        with redirect_stdout(io.StringIO()) as out:
            code = install.main(["--project", str(self.dir), *args])
        return code, out.getvalue()

    def seed(self, text):
        self.settings.parent.mkdir(parents=True, exist_ok=True)
        self.settings.write_text(text)

    def test_round_trip_keeps_other_settings(self):
        mine = {"model": "x", "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "mine.sh"}]}]}}
        self.seed(json.dumps(mine))
        self.assertEqual(self.run_install("--yes")[0], 0)
        now = json.loads(self.settings.read_text())
        self.assertEqual(len(now["hooks"]["Stop"]), 2)
        self.assertEqual(set(now["hooks"]), {"UserPromptSubmit", "SubagentStart", "PreToolUse", "Stop"})
        self.run_install("--yes")
        self.assertEqual(json.loads(self.settings.read_text()), now)  # installing twice adds nothing
        self.run_install("--uninstall", "--yes")
        self.assertEqual(json.loads(self.settings.read_text()), mine)
        self.assertFalse((self.dir / ".claude/hooks/backseat-driver").exists())
        self.assertEqual([p for p in (self.dir / ".claude").glob("skills/*")], [])

    def test_invalid_settings_are_left_alone(self):
        for text in ("{broken", "[]"):
            self.seed(text)
            self.assertEqual(self.run_install("--yes")[0], 1)
            self.assertEqual(self.settings.read_text(), text)
            self.assertFalse((self.dir / ".claude/hooks").exists())

    def test_backup_is_written(self):
        self.seed('{"model": "x"}')
        self.run_install("--yes")
        backups = list(self.settings.parent.glob("settings.json.before-backseat-driver-*"))
        self.assertEqual([b.read_text() for b in backups], ['{"model": "x"}'])

    def test_no_means_no(self):
        install.input = lambda prompt="": "n"
        self.addCleanup(lambda: delattr(install, "input"))
        self.assertIn("Nothing was changed", self.run_install()[1])
        self.assertFalse((self.dir / ".claude").exists())

    def test_edited_file_survives_uninstall(self):
        self.run_install("--yes")
        mine = self.dir / ".claude/hooks/backseat-driver/remind.py"
        mine.write_text("# my own version\n")
        self.assertIn("Kept", self.run_install("--uninstall", "--yes")[1])
        self.assertTrue(mine.exists())

    def test_reinstall_keeps_a_copy_of_an_edited_hook(self):
        self.run_install("--yes")
        folder = self.dir / ".claude/hooks/backseat-driver"
        (folder / "remind.py").write_text("# my own version\n")
        out = self.run_install("--yes")[1]
        self.assertLess(out.index("remind.py there is not the one shipped here"), out.index("Kept a copy"))
        self.assertEqual([p.read_text() for p in folder.glob("remind.py.before-*")], ["# my own version\n"])
        self.assertEqual((folder / "remind.py").read_bytes(), (HOOKS / "remind.py").read_bytes())

    def test_without(self):
        self.run_install("--yes", "--without", "disclose")
        self.assertNotIn("Stop", json.loads(self.settings.read_text())["hooks"])

    def test_installed_hook_runs(self):
        self.run_install("--yes")
        hook = json.loads(self.settings.read_text())["hooks"]["UserPromptSubmit"][0]["hooks"][0]
        path = hook["args"][0].replace("${CLAUDE_PROJECT_DIR}", str(self.dir))
        r = subprocess.run([sys.executable, path], input='{"hook_event_name": "UserPromptSubmit"}',
                           capture_output=True, text=True)
        self.assertIn("OWNER DECIDES", r.stdout)


if __name__ == "__main__":
    unittest.main()
