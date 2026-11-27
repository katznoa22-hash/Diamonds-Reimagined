# Approval Queue

Operations that need a human decision and were **deferred**, not done. Check off and date an item when it's resolved.

| # | Raised | Operation | Why it needs approval | Blocks |
|---|---|---|---|---|
| A1 | 2026-11-26 | Install GitHub CLI (`winget install GitHub.cli`), then `gh auth login` | Software installation; authentication | Creating the remote repository from the terminal; verifying GitHub auth |
| A2 | 2026-11-27 | Create the **private** Assignment 02 GitHub repository, add it as `origin`, and record it in `.claude/approved-remote.json` | External publication; repository visibility; `.claude/` edits are protected | All pushes. `safe-push.ps1` exits 3 until this is done. |
| A3 | 2026-11-27 | Add Avital as a collaborator on the remote | Collaborator permission change (denied to automation) | Avital pushing her work |
| A4 | 2026-11-27 | Install plotting libraries: `py -m pip install --user matplotlib numpy pandas` (optionally a `requirements.txt` plus a project `.venv`) | Software installation | Generating graphs in `scripts/graphs/` |
| A5 | 2026-11-27 | Optional: install Strawberry Perl so `latexmk` works | Software installation | Nothing (`build.ps1` replaces `latexmk`) |
| A6 | 2026-11-27 | Optional: `git config --local core.hooksPath scripts/githooks`, plus pre-commit/pre-push hooks that call `check_repo.py` | `git config` needs approval | Nothing. Checks already run inside `safe-commit`/`safe-push`. Hooks would also cover raw `git commit` and `git push` that a human approves. |
| A7 | 2026-11-27 | Cosmetic guard fix: don't log a second `no-objection` line after `allow-readonly` | `scripts/hooks/**` edits are protected | Nothing (audit-log readability only) |
| A9 | 2026-11-27 | Minor `safe-commit.ps1` change: print only the author name after committing, not `<email>` | `scripts/*.ps1` edits are protected | Nothing (the email shows only in the local terminal; it is in the commit metadata anyway) |
| A10 | 2026-11-27 | Optional: add `.gitattributes` (for example `* text=auto`) to settle the LF/CRLF warnings Git prints on Windows | Not protected, but it changes how every file is stored, so the team should agree | Nothing (warnings are harmless) |
| A11 | 2026-11-27 | **Apply `proposals/phase04/`** (review it, then run `apply.ps1` in a normal terminal, then restart Claude Code) | Protected files: `scripts/*.ps1`, `scripts/*.py`, `scripts/hooks/**`, `tests/**`, `CLAUDE.md`, `.claude/**`; the session is in `dontAsk` mode | LuaLaTeX build (R2), the 8 QA skills (R12), IEEE smoke test, QA tests |
| A12 | 2026-11-27 | Clean-clone build verification: `git clone` into a temporary folder, then run `scripts\build.ps1` there | `git clone` and running a script outside the project aren't allowlisted | R13 reproducibility proof |
| A13 | 2026-11-27 | Optional: enable Claude Code **Agent Teams** (experimental; per Claude Code's documentation it is enabled with an environment setting, which wasn't verified here) and restart | Protected settings change; experimental feature | Direct agent-to-agent messaging. The current workflow uses orchestrator relay plus `SendMessage` resume. |
| A14 | 2026-11-27 | Choose a permission mode for build-heavy work: in `dontAsk`, subagents' Bash form of the build (`powershell -File scripts/build.ps1`) is denied, so the Fixer can't regenerate by itself | Allowing that Bash form needs a protected settings change | The Fixer verifying its own fixes (the orchestrator does it for now) |
| A8 | 2026-11-27 | Decide whether to run unattended sessions with `--permission-mode dontAsk` (see `docs/automation-permissions.md` §6) | Choice of launch mode | Fully unattended runs |

## How the approved remote file should look (for A2)

```json
{ "remote": "origin", "url": "https://github.com/<owner>/<repo>.git", "branches": ["main"] }
```
Save it as `.claude/approved-remote.json`. Only a human should create or change it.
