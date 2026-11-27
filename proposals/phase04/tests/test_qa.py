"""Regression tests for the QA skill backend (scripts/qa/qa.py) and the phase-04 compliance infrastructure.

Run:  py -m unittest discover -s tests -v
"""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QA = ROOT / "scripts" / "qa" / "qa.py"
sys.path.insert(0, str(ROOT / "scripts" / "qa"))
import qa  # noqa: E402


def run(check):
    return subprocess.run([sys.executable, "-B", str(QA), check], cwd=ROOT, capture_output=True, text=True)


class TestRepositoryPasses(unittest.TestCase):
    """Source-level checks must pass on the committed tree (they don't depend on a build)."""

    def test_source_checks_pass(self):
        for check in ("bidi", "table", "code", "infra", "cls-version"):
            with self.subTest(check=check):
                proc = run(check)
                self.assertEqual(proc.returncode, 0, proc.stdout)

    def test_usage_error(self):
        self.assertEqual(run("nonexistent").returncode, 2)


class TestDetectors(unittest.TestCase):
    """Each check must actually detect the defect class it claims to cover."""

    def test_bidi_patterns(self):
        hebrew = "".join(chr(c) for c in (0x05E9, 0x05DC, 0x05D5, 0x05DD))   # built from code points:
        rlm = chr(0x200F)                                                    # keep the source ASCII-only
        self.assertTrue(qa.RTL.search(hebrew))
        self.assertTrue(qa.BIDI_CTRL.search("abc" + rlm + "def"))
        self.assertFalse(qa.RTL.search("Lab-grown diamonds"))

    def test_png_width(self):
        import tempfile
        header = b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\rIHDR" + (800).to_bytes(4, "big") + (600).to_bytes(4, "big")
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
            f.write(header)
        try:
            self.assertEqual(qa.png_width(Path(f.name)), 800)
        finally:
            Path(f.name).unlink()

    def test_frontmatter_parser(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write("---\nname: qa-x\ndescription: test skill\n---\n# body\n")
        try:
            self.assertEqual(qa.frontmatter(Path(f.name)), {"name": "qa-x", "description": "test skill"})
        finally:
            Path(f.name).unlink()


class TestComplianceInfrastructure(unittest.TestCase):
    def test_required_documents(self):
        for name in ("README.md", "PRD.md", "PLAN.md", "TODO.md", "docs/reproducibility.md", "docs/cls-changelog.md"):
            self.assertTrue((ROOT / name).is_file(), name)

    def test_all_qa_skills_installed(self):
        for s in qa.REQUIRED_SKILLS:
            self.assertTrue((ROOT / ".claude" / "skills" / s / "SKILL.md").is_file(), s)

    def test_build_uses_lualatex_only(self):
        build = (ROOT / "scripts" / "build.ps1").read_text(encoding="utf-8")
        self.assertIn("lualatex", build)
        self.assertNotRegex(build, r"\bxelatex\b")

    def test_ieee_style(self):
        self.assertRegex((ROOT / "diamonds.cls").read_text(encoding="utf-8"), r"style=ieee")

    def test_smoke_fixture_is_marked_synthetic(self):
        bib = (ROOT / "tests" / "fixtures" / "ieee-smoke.bib").read_text(encoding="utf-8")
        import re
        entries = len(re.findall(r"^@\w+\{", bib, re.M))
        marked = len(re.findall(r"note\s*=\s*\{SYNTHETIC TEST FIXTURE", bib))
        self.assertGreater(entries, 0)
        self.assertEqual(entries, marked)
        report_bib = (ROOT / "references" / "references.bib").read_text(encoding="utf-8")
        self.assertNotIn("fixture-", report_bib)


if __name__ == "__main__":
    unittest.main()
