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

## Final submission check (prompt 19, approved; 2026-11-30)

| Step | Result |
|---|---|
| Clone of `origin` into a new scratchpad folder `clean-final` | HEAD `725d38c` |
| Build | `Built output/main.pdf with LuaLaTeX (40 pages, 1 warnings in log, 3 passes)` |
| SHA-256 of the rebuilt PDF | `250BAB7079F550A90A2A7BF3BE6ADA881E3182A1880CB7113574A471208AE7B2` |
| SHA-256 of the committed `submission/Diamonds-Reimagined-noavital.pdf` | `250BAB7079F550A90A2A7BF3BE6ADA881E3182A1880CB7113574A471208AE7B2` |

**Byte-identical.** The same hash was also obtained on two different days in the repository, in a copy in another folder, and with the lecturer's plain sequence (`lualatex main.tex`, `biber main`, `lualatex main.tex` twice). Before class v0.6.2, two clean clones differed only in the 64-byte trailer `/ID` (path-derived) and their text was identical.

## Conclusion
R13 / RP1 (clean-clone build with one command) is **verified** for commits `73a80e6`, `a59d9da` and `725d38c`; the last was byte-identical to the committed PDF on Avital's toolchain (LuaHBTeX 1.25.7, MiKTeX 26.5). The build depends on the workstation prerequisites in `docs/workstation-setup.md` (MiKTeX with LuaLaTeX and Biber, Python with `requirements.txt`), which were already installed.

The temporary clone was left in the scratchpad: deletion commands are reserved to a human by the guard hook, and the scratchpad is cleared by the system.
