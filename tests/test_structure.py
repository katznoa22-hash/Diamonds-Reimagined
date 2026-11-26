"""Structure and integrity checks for Diamonds Reimagined.

Run:  py -m unittest discover -s tests -v
Set FINAL=1 to also require that no \\todo{} placeholders remain.
"""
import os
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DIRS = [
    ".claude/agents", ".claude/skills", "chapters", "figures", "graphs",
    "scripts", "data", "references", "prompts", "docs", "tests",
    "incidents", "output",
]
REQUIRED_FILES = [
    "README.md", "CLAUDE.md", ".gitignore", "main.tex", "diamonds.cls",
    "references/references.bib", "scripts/build.ps1",
    "incidents/TEMPLATE.md", "docs/environment-check.md",
    "prompts/01-project-initialization.md",
]
AGENTS = ["detector", "fixer", "red-team", "incident-investigator"]
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),          # GitHub tokens
    re.compile(r"github_pat_[A-Za-z0-9_]{40,}"),
    re.compile(r"sk-[A-Za-z0-9_-]{30,}"),               # API keys
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]
TEXT_SUFFIXES = {".md", ".tex", ".cls", ".bib", ".py", ".ps1", ".txt", ".csv", ".json", ".yml", ".yaml"}


class TestStructure(unittest.TestCase):
    def test_required_dirs(self):
        for d in REQUIRED_DIRS:
            self.assertTrue((ROOT / d).is_dir(), f"missing directory: {d}")

    def test_required_files(self):
        for f in REQUIRED_FILES:
            self.assertTrue((ROOT / f).is_file(), f"missing file: {f}")

    def test_agents_defined_with_frontmatter(self):
        for name in AGENTS:
            path = ROOT / ".claude" / "agents" / f"{name}.md"
            self.assertTrue(path.is_file(), f"missing agent: {name}")
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---"), f"{name}: no frontmatter")
            self.assertIn(f"name: {name}", text)
            self.assertIn("description:", text)


class TestLatex(unittest.TestCase):
    def test_included_chapters_exist(self):
        main = (ROOT / "main.tex").read_text(encoding="utf-8")
        chapters = re.findall(r"\\(?:include|input)\{([^}]+)\}", main)
        self.assertTrue(chapters, "main.tex includes no chapters")
        for ch in chapters:
            self.assertTrue((ROOT / f"{ch}.tex").is_file(), f"missing chapter file: {ch}.tex")

    def test_main_uses_custom_class(self):
        main = (ROOT / "main.tex").read_text(encoding="utf-8")
        self.assertRegex(main, r"\\documentclass(\[[^\]]*\])?\{diamonds\}")

    def test_chapters_have_no_ad_hoc_styling(self):
        banned = re.compile(r"\\(definecolor|setmainfont|setsansfont|usepackage|pagecolor)\b")
        for f in (ROOT / "chapters").glob("*.tex"):
            hits = banned.findall(f.read_text(encoding="utf-8"))
            self.assertFalse(hits, f"{f.name}: styling belongs in diamonds.cls ({hits})")

    @unittest.skipUnless(os.environ.get("FINAL") == "1", "set FINAL=1 for the final-build check")
    def test_no_placeholders_in_final(self):
        for f in (ROOT / "chapters").glob("*.tex"):
            self.assertNotIn("\\todo{", f.read_text(encoding="utf-8"), f"placeholder left in {f.name}")


class TestIntegrity(unittest.TestCase):
    def _tracked_or_all_files(self):
        try:
            out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                                 cwd=ROOT, capture_output=True, text=True, check=True).stdout
            return [ROOT / p for p in out.splitlines() if p]
        except (OSError, subprocess.CalledProcessError):
            return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]

    def test_no_secrets_in_repo_files(self):
        for path in self._tracked_or_all_files():
            if path.suffix.lower() not in TEXT_SUFFIXES or not path.is_file():
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pat in SECRET_PATTERNS:
                self.assertIsNone(pat.search(text), f"possible secret in {path.relative_to(ROOT)}")

    def test_no_env_files(self):
        for path in self._tracked_or_all_files():
            self.assertFalse(path.name == ".env" or path.name.startswith(".env."),
                             f"env file should not be in repo: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    unittest.main()
