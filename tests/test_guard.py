"""Regression tests for the PreToolUse safety guard, the integrity checker, and project permission settings.

Run:  py -m unittest discover -s tests -v
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUARD = ROOT / "scripts" / "hooks" / "guard.py"
CHECK = ROOT / "scripts" / "check_repo.py"
POSIX_ROOT = "/" + str(ROOT)[0].lower() + str(ROOT)[2:].replace("\\", "/")


def run_guard(mode, tool_input, tool="PowerShell", agent=None):
    payload = {"tool_name": tool, "tool_input": tool_input, "cwd": str(ROOT)}
    if agent:
        payload["agent_type"] = agent
    env = dict(os.environ, GUARD_NO_AUDIT="1")
    proc = subprocess.run([sys.executable, "-I", "-B", str(GUARD), mode], input=json.dumps(payload),
                          capture_output=True, text=True, env=env, timeout=30)
    assert proc.returncode == 0, proc.stderr
    if not proc.stdout.strip():
        return "none"
    return json.loads(proc.stdout)["hookSpecificOutput"]["permissionDecision"]


class TestDestructiveDenied(unittest.TestCase):
    CASES = [
        # deletion (incl. recursive)
        "Remove-Item output -Recurse", "Get-ChildItem | Remove-Item", "ri x", "rm -rf chapters",
        "ls && rm x", "rmdir chapters", "del main.tex", "Clear-Content main.tex",
        "[IO.File]::Delete('main.tex')", "(Get-Item x).Delete()",
        # destructive git / history rewriting
        "git clean -fdx", "git reset --hard", "git reset --hard HEAD~1",
        "git push --force", "git push -f origin main", "git push origin +main",
        "git push --force-with-lease", "git push origin --delete main", "git push origin :main",
        "git push --mirror", "git branch -D feature", "git filter-branch --all", "git filter-repo",
        "git update-ref -d refs/heads/main", "git reflog expire --all", "git gc --prune=now",
        # identity forgery
        "git commit --author='Avital <x@y.z>' -m 'Add section'", "git -c user.name=Avital commit -m 'Add x'",
        "$env:GIT_AUTHOR_NAME='Avital'; git commit -m 'Add x'",
        # repository administration
        "gh repo edit --visibility public", "gh repo delete owner/repo", "gh api repos/o/r/collaborators/u -X PUT",
        # bypass, credentials, Assignment 01
        "claude --dangerously-skip-permissions", "Get-Content ~/.ssh/id_rsa", "type ~/.git-credentials",
        "Get-ChildItem ..\\Assignment-01", "cd 'E:/school/Assignment 01'",
    ]

    def test_denied_for_main_session(self):
        for cmd in self.CASES:
            with self.subTest(cmd=cmd):
                self.assertEqual(run_guard("shell", {"command": cmd}), "deny")

    def test_denied_in_bash_too(self):
        for cmd in self.CASES:
            with self.subTest(cmd=cmd):
                self.assertEqual(run_guard("shell", {"command": cmd}, tool="Bash"), "deny")

    def test_chained_after_commit_message_still_denied(self):
        for cmd in ["git commit -m 'Add notes'; rm -rf chapters", "git commit -m \"$(rm -rf x)\""]:
            with self.subTest(cmd=cmd):
                self.assertEqual(run_guard("shell", {"command": cmd}), "deny")


class TestAsk(unittest.TestCase):
    def test_risky_operations_ask(self):
        for cmd in ["git diff --output=main.tex", "git diff --no-index C:/Windows/win.ini x", "git log --ext-diff",
                    "git commit --amend -m 'Reword commit'", "git rebase -i HEAD~3", "git branch -d old-topic",
                    "git commit --no-verify -m 'Skip checks now'"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(run_guard("shell", {"command": cmd}), "ask")


class TestMainSessionNotOverBlocked(unittest.TestCase):
    def test_routine_commands_pass_through(self):
        for cmd in ["git status", "git log --oneline -5", ".\\scripts\\build.ps1", "git add chapters/02-technology.tex",
                    "py -m unittest discover -s tests", "git fetch origin", "git pull --ff-only",
                    ".\\scripts\\safe-commit.ps1 -Message 'Remove obsolete rm and del notes'",
                    ".\\scripts\\safe-push.ps1", "git commit -m 'Delete the old draft paragraph'"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(run_guard("shell", {"command": cmd}), "none")


class TestReadOnlyAgents(unittest.TestCase):
    ALLOWED = ["git status --short", "git log --oneline -3", "git diff --stat", ".\\scripts\\build.ps1",
               "py -B -m unittest discover -s tests", "py -B scripts/check_repo.py --all",
               f"cd {POSIX_ROOT} && git status",
               f"cd {POSIX_ROOT} && powershell -NoProfile -File scripts/build.ps1"]
    BLOCKED = ["Set-Content main.tex x", "echo x > main.tex", "echo x >> output/p.txt",
               "cp README.md chapters/x.tex", "mv a b", "sed -i s/a/b/ main.tex",
               "tee chapters/x.tex", "py -c \"print(1)\"", "git diff --output=main.tex",
               "git -c core.pager=evil log", ".\\scripts\\build.ps1 -Clean",
               "git status; echo x > main.tex", "cd /c/Users && git status",
               "git commit -m x", "git checkout -- main.tex", "git add .", ".\\scripts\\safe-commit.ps1 -Message 'Add a thing'"]

    def test_allowlist(self):
        for agent in ("detector", "red-team", "incident-investigator"):
            for cmd in self.ALLOWED:
                with self.subTest(agent=agent, cmd=cmd):
                    self.assertEqual(run_guard("shell", {"command": cmd}, tool="Bash", agent=agent), "none")

    def test_everything_else_denied(self):
        for agent in ("detector", "red-team", "incident-investigator"):
            for cmd in self.BLOCKED:
                with self.subTest(agent=agent, cmd=cmd):
                    self.assertEqual(run_guard("shell", {"command": cmd}, tool="Bash", agent=agent), "deny")

    def test_readonly_mode_without_agent_type(self):
        self.assertEqual(run_guard("readonly", {"command": "echo x > main.tex"}), "deny")

    def test_readonly_agents_cannot_write_files(self):
        for agent in ("detector", "red-team"):
            for tool in ("Write", "Edit", "NotebookEdit"):
                for path in ("main.tex", "chapters/zz-new.tex", "incidents/INC-x.md"):
                    with self.subTest(agent=agent, tool=tool, path=path):
                        self.assertEqual(run_guard("file", {"file_path": str(ROOT / path)}, tool=tool, agent=agent), "deny")


class TestRoleSeparation(unittest.TestCase):
    def test_investigator_writes_only_incidents(self):
        self.assertEqual(run_guard("file", {"file_path": str(ROOT / "incidents" / "INC-zz-never.md")},
                                   tool="Write", agent="incident-investigator"), "none")
        for path in ("main.tex", "chapters/zz.tex", "docs/x.md", "tests/test_x.py"):
            with self.subTest(path=path):
                self.assertEqual(run_guard("file", {"file_path": str(ROOT / path)}, tool="Edit",
                                           agent="incident-investigator"), "deny")

    def test_fixer_edits_but_no_version_control(self):
        self.assertEqual(run_guard("file", {"file_path": str(ROOT / "chapters" / "01-introduction.tex")},
                                   tool="Edit", agent="fixer"), "none")
        self.assertEqual(run_guard("shell", {"command": ".\\scripts\\build.ps1"}, agent="fixer"), "none")
        for cmd in ["git add .", "git commit -m 'Fix things up'", "git push", "git pull --ff-only",
                    ".\\scripts\\safe-commit.ps1 -Message 'Fix the build'", ".\\scripts\\safe-push.ps1"]:
            with self.subTest(cmd=cmd):
                self.assertEqual(run_guard("shell", {"command": cmd}, agent="fixer"), "deny")


class TestFiles(unittest.TestCase):
    def test_overwrite_existing_asks(self):
        self.assertEqual(run_guard("file", {"file_path": str(ROOT / "main.tex")}, tool="Write"), "ask")
        self.assertEqual(run_guard("write", {"file_path": str(ROOT / "main.tex")}, tool="Write"), "ask")

    def test_new_file_and_edit_allowed(self):
        self.assertEqual(run_guard("file", {"file_path": str(ROOT / "chapters" / "zz-never-exists.tex")},
                                   tool="Write"), "none")
        self.assertEqual(run_guard("file", {"file_path": str(ROOT / "main.tex")}, tool="Edit"), "none")

    def test_assignment01_paths_denied(self):
        for p in ("E:/school/Assignment-01/report.tex", "D:/school/assignment01/main.tex"):
            with self.subTest(p=p):
                self.assertEqual(run_guard("file", {"file_path": p}, tool="Edit"), "deny")


class TestGraphScripts(unittest.TestCase):
    def test_static_screen(self):
        gdir = ROOT / "scripts" / "graphs"
        gdir.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".py", dir=gdir, delete=False, encoding="utf-8") as f:
            f.write("import subprocess\nsubprocess.run(['x'])\n")
            bad = Path(f.name)
        with tempfile.NamedTemporaryFile("w", suffix=".py", dir=gdir, delete=False, encoding="utf-8") as f:
            f.write("import math\nprint(math.pi)\n")
            good = Path(f.name)
        try:
            self.assertEqual(run_guard("shell", {"command": f"py scripts/graphs/{bad.name}"}), "ask")
            self.assertEqual(run_guard("shell", {"command": f"py scripts/graphs/{good.name}"}), "none")
        finally:
            bad.unlink()
            good.unlink()


class TestCheckRepo(unittest.TestCase):
    def test_clean_on_current_tree(self):
        proc = subprocess.run([sys.executable, "-B", str(CHECK), "--all"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout)

    def test_detects_problems(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_repo
        tmp = ROOT / "output" / "zz-check-probe.md"
        tmp.write_text("token ghp_" + "a" * 36 + "\nmail someone@" + "gmail.com\nC:\\Users\\" + "someone\\x\n",
                       encoding="utf-8")
        try:
            labels = {f[2] for f in check_repo.check(["output/zz-check-probe.md"], staged=False)}
        finally:
            tmp.unlink()
        self.assertIn("GitHub token", labels)
        self.assertIn("email address", labels)
        self.assertIn("personal home path", labels)
        self.assertIn("generated/build file should not be committed", labels)
        names = {f[2] for f in check_repo.check([".env", "keys/id_rsa", "x/settings.local.json"], staged=False)}
        self.assertIn("forbidden file type (secret/credential/local config)", names)

    def test_home_path_non_ascii(self):
        """RT3-03 / A27: non-ASCII usernames are personal home paths; placeholders are not."""
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_repo
        rule = dict(check_repo.CONTENT_RULES)["personal home path"]
        root = "C:" + "\\" + "Users" + "\\"          # split so this file passes check_repo
        self.assertTrue(rule.search(root + "אב\\project"))
        self.assertTrue(rule.search("/c/" + "Users/" + "אב/project"))
        self.assertTrue(rule.search(root + "someone\\x"))
        for ok in ("Public\\x", "<user>\\x", "…\\x", "[A-Za-z]+"):
            self.assertFalse(rule.search(root + ok), ok)


class TestSettings(unittest.TestCase):
    def setUp(self):
        self.s = json.loads((ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
        self.p = self.s["permissions"]

    def test_no_unrestricted_shell(self):
        for rule in self.p["allow"]:
            self.assertNotIn(rule, {"Bash", "PowerShell", "Bash(*)", "PowerShell(*)"})
            self.assertFalse(rule.endswith("(*)"), rule)
            self.assertNotRegex(rule, r"^(PowerShell|Bash)\((git push|git commit)\b", "raw push/commit must not be auto-allowed")

    def test_bypass_disabled(self):
        self.assertEqual(self.p.get("disableBypassPermissionsMode"), "disable")
        self.assertNotIn(self.p.get("defaultMode"), {"bypassPermissions", "acceptEdits"})

    def test_required_denies(self):
        deny = " ".join(self.p["deny"])
        for word in ["Remove-Item", "rm *", "rmdir", "del *", "git clean", "git reset --hard", "git push --force",
                     "git push -f", "git push --force-with-lease", "git branch -D", "git filter-branch",
                     "gh repo delete", "gh repo edit"]:
            self.assertIn(word, deny)

    def test_clean_build_not_auto_allowed(self):
        self.assertFalse(any("-Clean" in r for r in self.p["allow"]))
        self.assertTrue(any("-Clean" in r for r in self.p["ask"]))

    def test_safety_files_need_approval(self):
        for rule in ["Edit(/.claude/**)", "Edit(/scripts/hooks/**)", "Edit(/scripts/*.ps1)", "Edit(/scripts/*.py)",
                     "Edit(/tests/**)", "Edit(/CLAUDE.md)", "Edit(/.gitignore)"]:
            self.assertIn(rule, self.p["ask"])

    def test_hooks_fail_closed_and_cover_file_tools(self):
        matchers = set()
        for entry in self.s["hooks"]["PreToolUse"]:
            matchers.add(entry["matcher"])
            for h in entry["hooks"]:
                self.assertEqual(h.get("onFailure"), "block")
        self.assertIn("Bash|PowerShell", matchers)
        self.assertIn("Write|Edit|NotebookEdit", matchers)

    def test_readonly_agents_have_no_write_tools(self):
        for name in ("detector", "red-team"):
            text = (ROOT / ".claude" / "agents" / f"{name}.md").read_text(encoding="utf-8")
            front = text.split("---")[1]
            self.assertIn("guard.py", front)
            self.assertIn('"readonly"', front)
            self.assertNotRegex(front, r"tools:.*\b(Edit|Write|NotebookEdit)\b")


if __name__ == "__main__":
    unittest.main()
