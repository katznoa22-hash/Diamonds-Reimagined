# Agent run: clean-clone reproducibility test (A12, 2026-11-29)

- **Approved by:** Avital (prompt 16): "Approve A12 for a clean-clone reproducibility test in a separate directory without modifying the original repository."
- **Session:** Avital's workstation; main session (orchestrator). No subagent.
- **Clone source:** the approved remote `origin` (GitHub), not the local working copy, so the test covers exactly what was pushed.
- **Location:** a fresh folder `clean-clone` in the session's temporary scratchpad, outside the repository. It is not tracked and is not part of the project.

## Commands and results

| Step | Command (run from the original repository folder) | Result |
|---|---|---|
| Clone | `git clone --quiet <origin URL> <scratchpad>\clean-clone` | exit 0; HEAD `73a80e6`; 0 modified files |
| Build | `pwsh -NoProfile -File <clone>\scripts\build.ps1` | `Built output/main.pdf with LuaLaTeX (39 pages, 1 warnings in log, 3 passes)`, exit 0 |
| Smoke test | `pwsh -NoProfile -File <clone>\scripts\build.ps1 -SmokeTest` | `Built output/qa/smoke/ieee-smoke.pdf with LuaLaTeX (4 pages, 1 warnings in log, 3 passes)`, exit 0 |
| Tests (inside the clone) | `py -B -m unittest discover -s tests` | `OK (skipped=1)` |
| QA (inside the clone) | `py -B scripts/qa/qa.py super` | `super: 0 FAIL, 14 WARN` |
| Original repository afterwards | `git status --short`; `git log --oneline -1` | 0 modified files; HEAD `73a80e6` (unchanged) |

## V4 re-run (approved by Avital in the session, prompt 17)

| Step | Result |
|---|---|
| Clone of `origin` into a new scratchpad folder `clean-clone-v4` | exit 0; HEAD `a59d9da` (V4) |
| Build | `Built output/main.pdf with LuaLaTeX (40 pages, 1 warnings in log, 3 passes)`, exit 0 |
| Smoke test | `Built output/qa/smoke/ieee-smoke.pdf with LuaLaTeX (4 pages, 1 warnings in log, 3 passes)`, exit 0 |
| Tests (inside the clone) | `OK (skipped=1)` |
| QA (inside the clone) | `qa-super --final`: `super: 0 FAIL, 14 WARN` |
| Original repository afterwards | 0 modified files; HEAD `a59d9da` |

## Conclusion
R13 / RP1 (clean-clone build with one command) is **verified** for commit `73a80e6`. The build depends on the workstation prerequisites in `docs/workstation-setup.md` (MiKTeX with LuaLaTeX and Biber, Python with `requirements.txt`), which were already installed.

The temporary clone was left in the scratchpad: deletion commands are reserved to a human by the guard hook, and the scratchpad is cleared by the system.
