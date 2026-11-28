# INC-20261128-02: Guard hook crashed on a non-ASCII project path

| Field | Value |
|---|---|
| Status | resolved (prevention test installed: `tests/test_guard_audit.py`, A22) |
| Severity | high |
| Detected by | human (orchestrator session on Avital's workstation) |
| Detected at | 2026-11-28 (time not recorded) |
| Affected files | `scripts/hooks/guard.py` |
| Related commits | none yet (fix uncommitted at the time of writing) |

## Summary
On a workstation whose project path contains Hebrew characters, the PreToolUse guard hook raised `UnicodeEncodeError` in `audit()`. Because the hook is configured with `onFailure: "block"`, every Write, Edit and Bash call whose input contained the path was blocked, stopping V2 WP1. Nothing was written or bypassed while the hook was broken.

## Timeline
| Time | Event |
|---|---|
| 2026-11-28 | A Bash call and a Write to `references/references.bib` fail with the traceback below |
| 2026-11-28 | An Edit to `scripts/hooks/guard.py` (authorized fix) fails the same way; the orchestrator stops and asks the human to apply the fix |
| 2026-11-28 | Avital applies the one-line fix manually (a first attempt lost the indentation and was corrected with `sed`) |
| 2026-11-28 | Orchestrator verifies: `git diff` shows one changed line (103), `py_compile` passes, `tests.test_guard` 24 tests OK; the next Write succeeds |

## Evidence
```
File ".../scripts/hooks/guard.py", line 178, in file_policy
    audit("no-objection")
File ".../scripts/hooks/guard.py", line 102, in audit
    f.write(line + "\n")
UnicodeEncodeError: 'utf-8' codec can't encode character '\udc90' in position 59: surrogates not allowed
```
Diff of the fix:
```diff
@@ -103 +103 @@ def audit(decision):
-    except OSError:
+    except (OSError, UnicodeError):
```

## Root cause
**Verified:** `audit()` is documented as "Never fails the hook", but caught only `OSError`. The audit line includes the command or file path; on this workstation it contained a lone surrogate (`\udc90`) that the UTF-8 log writer cannot encode, so the `UnicodeEncodeError` escaped and failed the hook, which blocks on failure.

**Hypotheses (unverified):** the surrogate comes from the hook's stdin being decoded with a non-UTF-8 code page under `py -I`; Noa's workstation (ASCII path) is not affected, which is why tests and earlier sessions passed.

### 5 whys
1. Why were all writes blocked? The guard hook exited with an exception and is configured to block on failure.
2. Why did it raise? `audit()` could not encode the path into the UTF-8 audit log.
3. Why was that not caught? The handler caught `OSError` only, contrary to the function's own contract.
4. Why was it not found earlier? The guard tests set `GUARD_NO_AUDIT=1` and use ASCII paths, so the audit write path was never exercised with non-ASCII input.
5. Why only now? This is the first session run from a workstation with a non-ASCII project path.

## Resolution
`scripts/hooks/guard.py:103` now catches `(OSError, UnicodeError)`. No policy, allow, deny or ask rule changed; an unencodable audit line is skipped, as the docstring already promised. The change to a protected file was approved by the project owner in the session and is justified in `docs/decisions.md` (D71).

## Prevention
- [x] Test added in `tests/`: `tests/test_guard_audit.py` (from the proposal; approved as A22)
- [ ] Rule added to `CLAUDE.md`: not needed
- [ ] Agent prompt updated: not needed

## Lessons learned
- A safety hook that blocks on failure must make its non-essential side effects (logging) truly non-fatal, or a logging bug becomes a full outage.
- Tests that disable a code path (`GUARD_NO_AUDIT`) should be complemented by one test that exercises it with hostile input.
