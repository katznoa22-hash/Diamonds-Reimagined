# Final Infrastructure Verification (prompt 05, 2026-11-27)

This records real results only. Owner-reported results are labelled as such; everything else was run by Claude Code in this session (permission mode `dontAsk`).

## 1. Owner-reported (applied `proposals/phase04` outside Claude Code)
LuaLaTeX build exit 0, 8 pages · smoke test exit 0 · 43 tests (42 passed, 1 skipped) · qa-super exit 0, 0 FAIL, 17 WARN · 8 QA skills installed · matplotlib 3.11.2, NumPy 2.5.5, pandas 3.1.1 installed · GitHub CLI installation failed with exit code 1603 (optional; not retried).

## 2. Applied changes inspected
- `git status` showed the 5 replaced or patched tracked files (`.claude/settings.json`, `.claude/skills/build-report/SKILL.md`, `CLAUDE.md`, `scripts/build.ps1`, `scripts/hooks/guard.py`) and the new files (`scripts/qa/`, 8 `.claude/skills/qa-*`, `tests/fixtures/`, `tests/test_qa.py`).
- `git diff scripts/hooks/guard.py` matches the committed patch files `proposals/phase04/patches/guard-1..4` line for line, as does the `settings.json` allow/ask insertion (lines 67–83, 91).
- The new files were **not** byte-compared with `proposals/`. No allowlisted command does that.

## 3. Independent re-runs by Claude (main session, PowerShell 7 tool)
| Check | Command | Result |
|---|---|---|
| Build | `.\scripts\build.ps1` | `Built output/main.pdf with LuaLaTeX (8 pages, 2 warnings in log, 2 passes)` |
| Engine | `output/main.log`, line 1 | `This is LuaHBTeX, Version 1.24.0 (MiKTeX 25.12)` |
| Smoke test | `.\scripts\build.ps1 -SmokeTest` | `Built output/qa/smoke/ieee-smoke.pdf with LuaLaTeX (5 pages, 1 warnings in log, 2 passes)` |
| Tests | `py -B -m unittest discover -s tests` | `Ran 43 tests … OK (skipped=1)` |
| QA | `py -B scripts/qa/qa.py super` | `super: 0 FAIL, 17 WARN` |
| Skill invocation | Skill tool → `qa-cls-version` | Loaded from `.claude/skills/qa-cls-version`; `PASS qa-cls-version class v0.3 (2026/11/27) consistent with changelog` |
| Python libraries | `py scripts/graphs/env_check.py` (allowed graph route; screened by the guard) | `matplotlib 3.11.2`, `numpy 2.5.5`, `pandas 3.1.1`, `rendered output/qa/graph-env-check.pdf (12042 bytes)` |

### The 17 remaining warnings (qa-super)
- **15 × qa-code "line longer than 120 characters"**, all in protected safety files:
  - `scripts/check_repo.py`: 24, 25, 27
  - `scripts/hooks/guard.py`: 35, 37, 43, 47, 49, 53, 72, 233
  - `scripts/qa/qa.py`: 325
  - `tests/test_guard.py`: 99, 121, 209

  These are cosmetic (mostly long regex patterns). Editing them needs approval, so they're left as they are.
- **qa-typeset "8 pages; the final report needs at least 25"**: expected; V1 hasn't started.
- **qa-typeset "6 \todo placeholder(s)"**: expected placeholders.

None is a FAIL. The two qa-typeset warnings turn into FAILs under `--final` (the V4 gate), as designed.

## 4. Fixer build test (real agent run)
**Result: the Fixer still cannot build.**

| Try | Command (Bash tool) | Outcome |
|---|---|---|
| 1 | `cd /c/… && powershell -NoProfile -File scripts/build.ps1; echo "EXIT=$?"` | Denied by Claude Code (`dontAsk`): the compound command doesn't match the exact allow rule |
| 2 (resumed through SendMessage with the exact commands) | `powershell -NoProfile -File scripts/build.ps1` | **exit 1**: `…build.ps1 cannot be loaded because running scripts is disabled on this system.` (`UnauthorizedAccess`), meaning Windows PowerShell 5.1's execution policy |
| 2 | `py -B -m unittest discover -s tests` | `Ran 43 tests`, `FAILED (failures=1, skipped=1)`: qa-infra `build input not tracked by Git … [scripts/graphs/env_check.py]`. This was a **correct detection**: the file was new and not yet committed. |
| 2 | `powershell -NoProfile -File scripts/build.ps1 -SmokeTest` | exit 1, same execution-policy error |

The Fixer rightly did **not** add `-ExecutionPolicy Bypass` or change the policy. Proposed resolution: **A15** (allow `pwsh -NoProfile -File scripts/build.ps1`). It's recorded as a follow-up in INC-20261127-02.

## 5. Commit
`.\scripts\safe-commit.ps1` created **`546de1e`** "Record applied phase-04 infrastructure and final V0 verification". Before committing it ran `check_repo --staged` (OK, 30 files), the tests (43, OK, 1 skipped), and the LuaLaTeX build (8 pages, settled).

## 6. Clean-clone reproducibility: not permitted in this session
After the commit, `git clone --quiet . <scratchpad>\clean-clone` was **denied**: `Permission to use PowerShell has been denied because Claude Code is running in don't ask mode.` It wasn't retried in another form. **Clean-clone reproducibility (R13) is therefore unverified by Claude.** It stays open as A12.

What *is* verified: `qa-infra` PASS ("tracked inputs"), meaning every `\include`, `\addbibresource`, and graphics input, and every graph generator and data file, is tracked by Git.

**Human command (any terminal; uses a temporary folder and leaves the repository untouched):**
```powershell
$t = Join-Path $env:TEMP "dr-clean-clone"
git clone --quiet "<path-to-repo>" $t
pwsh -NoProfile -File "$t\scripts\build.ps1"            # expect: Built output/main.pdf with LuaLaTeX (8 pages ...)
pwsh -NoProfile -File "$t\scripts\build.ps1" -SmokeTest # expect: Built output/qa/smoke/ieee-smoke.pdf ...
```
Send the result lines to Claude to record. Delete the temporary folder yourself afterwards.

## 7. V1 readiness
| Gate | Status |
|---|---|
| LuaLaTeX build, IEEE style, class v0.3 | ✅ verified |
| QA skills (8) operational; qa-super 0 FAIL | ✅ verified |
| Tests, guard, safe-commit | ✅ verified |
| Plotting stack (V2 graphs) | ✅ verified |
| Detector, Red Team, Investigator, orchestrator relay | ✅ verified in phase 04 |
| Fixer self-build | ❌ blocked (A15). Mitigation: the orchestrator rebuilds after every Fixer change. |
| Clean-clone build | ⚠️ not run (A12); inputs are tracked (qa-infra) |
| Shared remote | ⚠️ not created yet (A2/A3, by the owners' decision) |

**Verdict: ready for V1, with two caveats** (A15 has a working mitigation, and A12 is pending). Neither blocks research or drafting. A2/A3 are needed before Avital can contribute through Git.
