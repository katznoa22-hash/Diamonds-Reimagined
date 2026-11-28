"""Regression test for INC-20261128-02: the guard's audit logger must never
fail the hook, even when the logged command or path contains a lone surrogate
(as produced by a non-ASCII project path decoded with a non-UTF-8 code page).
Installed from proposals/v2/tests/test_guard_audit_unicode.md (approval A22)."""
import importlib.util
import os
import pathlib
import tempfile
import unittest

GUARD = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "hooks" / "guard.py"


def load_guard():
    spec = importlib.util.spec_from_file_location("guard_under_test", GUARD)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)   # main() is guarded by __name__
    return module


class AuditUnicodeTest(unittest.TestCase):
    def setUp(self):
        self._saved = os.environ.pop("GUARD_NO_AUDIT", None)

    def tearDown(self):
        if self._saved is not None:
            os.environ["GUARD_NO_AUDIT"] = self._saved

    def test_audit_never_raises_on_lone_surrogate(self):
        guard = load_guard()
        with tempfile.TemporaryDirectory() as d:
            guard.AUDIT_LOG = os.path.join(d, "audit.log")
            guard._ctx.update(tool="Write", cmd="D:\\proj\\\udc90\\x.tex", mode="default")
            guard.audit("no-objection")   # must not raise

    def test_audit_still_writes_plain_lines(self):
        guard = load_guard()
        with tempfile.TemporaryDirectory() as d:
            guard.AUDIT_LOG = os.path.join(d, "audit.log")
            guard._ctx.update(tool="Write", cmd="chapters/02-technology.tex", mode="default")
            guard.audit("no-objection")
            with open(guard.AUDIT_LOG, encoding="utf-8") as f:
                self.assertIn("no-objection", f.read())


if __name__ == "__main__":
    unittest.main()
