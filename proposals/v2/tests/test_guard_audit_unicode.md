# Proposal: regression test for INC-20261128-02 (guard audit with non-ASCII input)

Status: **proposal only.** `tests/**` is protected; install after approval (A22).

Add to `tests/test_guard.py` (or a new `tests/test_guard_audit.py`):

```python
import importlib.util, os, pathlib, tempfile, unittest

GUARD = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "hooks" / "guard.py"

class AuditUnicodeTest(unittest.TestCase):
    def test_audit_never_raises_on_lone_surrogate(self):
        spec = importlib.util.spec_from_file_location("guard", GUARD)
        guard = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(guard)
        with tempfile.TemporaryDirectory() as d:
            guard.AUDIT_LOG = os.path.join(d, "audit.log")
            os.environ.pop("GUARD_NO_AUDIT", None)
            guard._ctx.update(tool="Write", cmd="D:\\proj\\\udc90\\x.tex", mode="default")
            guard.audit("no-objection")   # must not raise

if __name__ == "__main__":
    unittest.main()
```

Check before installing: confirm that `AUDIT_LOG` and `_ctx` are module-level names in `guard.py` (they are as of 2026-11-28), and that importing the module does not run `main()`.
