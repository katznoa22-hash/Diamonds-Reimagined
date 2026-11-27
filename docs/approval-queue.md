# Approval Queue

Operations that need a human decision and were **deferred**, not done. Check off and date an item when it's resolved.

| # | Raised | Operation | Why it needs approval | Blocks |
|---|---|---|---|---|
| A1 | 2026-11-26 | ~~Install GitHub CLI (`winget install GitHub.cli`), then `gh auth login`~~ **Closed 2026-11-27 as optional:** the owner's attempt outside Claude Code failed with **exit code 1603** (owner report, prompt 05). Not retried; the repository can be created on the GitHub website. | Software installation; authentication | Nothing essential |
| A2 | 2026-11-27 | **Repository created by the owner (public): `https://github.com/katznoa22-hash/Diamonds-Reimagined.git`** (prompt 06). Still to do (human): `git remote add origin …`, create and commit `.claude/approved-remote.json`, then `safe-push`. `git remote add` was **denied** in `dontAsk` mode. Exact commands are in `docs/agent-runs/2026-11-27-publication-audit.md` and the prompt-06 summary. | External publication; repository visibility; `.claude/` edits are protected | All pushes. `safe-push.ps1` exits 3 until this is done. |
| A3 | 2026-11-27 | Add Avital as a collaborator on the remote | Collaborator permission change (denied to automation) | Avital pushing her work |
| A4 | 2026-11-27 | ✅ **Done 2026-11-27 (owner):** matplotlib 3.11.2, numpy 2.5.5, pandas 3.1.1. Imports and a PDF render verified by `py scripts/graphs/env_check.py`. Pinned in `requirements.txt`. | Software installation | — |
| A5 | 2026-11-27 | Optional: install Strawberry Perl so `latexmk` works | Software installation | Nothing (`build.ps1` replaces `latexmk`) |
| A6 | 2026-11-27 | Optional: `git config --local core.hooksPath scripts/githooks`, plus pre-commit/pre-push hooks that call `check_repo.py` | `git config` needs approval | Nothing. Checks already run inside `safe-commit`/`safe-push`. Hooks would also cover raw `git commit` and `git push` that a human approves. |
| A7 | 2026-11-27 | ✅ **Done (applied with phase 04, patch guard-4):** no second `no-objection` line after `allow-readonly` | `scripts/hooks/**` edits are protected | — |
| A9 | 2026-11-27 | Minor `safe-commit.ps1` change: print only the author name after committing, not `<email>` | `scripts/*.ps1` edits are protected | Nothing (the email shows only in the local terminal; it is in the commit metadata anyway) |
| A10 | 2026-11-27 | Optional: add `.gitattributes` (for example `* text=auto`) to settle the LF/CRLF warnings Git prints on Windows | Not protected, but it changes how every file is stored, so the team should agree | Nothing (warnings are harmless) |
| A11 | 2026-11-27 | ✅ **Done 2026-11-27 (owner, outside Claude Code).** Re-verified by Claude in prompt 05: LuaLaTeX build, smoke test, 43 tests, qa-super 0 FAIL. ~~Apply `proposals/phase04/`~~ | Protected files: `scripts/*.ps1`, `scripts/*.py`, `scripts/hooks/**`, `tests/**`, `CLAUDE.md`, `.claude/**`; the session is in `dontAsk` mode | LuaLaTeX build (R2), the 8 QA skills (R12), IEEE smoke test, QA tests |
| A12 | 2026-11-27 | Clean-clone build verification: `git clone` into a temporary folder, then run `scripts\build.ps1` there. **Attempted in prompt 05 and denied (`dontAsk`)**; the exact commands are in `docs/agent-runs/2026-11-27-final-infrastructure-verification.md` §6 | `git clone` and running a script outside the project aren't allowlisted | R13 reproducibility proof |
| A13 | 2026-11-27 | Optional: enable Claude Code **Agent Teams** (experimental; per Claude Code's documentation it is enabled with an environment setting, which wasn't verified here) and restart | Protected settings change; experimental feature | Direct agent-to-agent messaging. The current workflow uses orchestrator relay plus `SendMessage` resume. |
| A14 | 2026-11-27 | ~~Allow the subagents' Bash form of the build~~ **Superseded by A15:** the Bash allow rules were applied, but the command still fails, on Windows' execution policy | — | — |
| A15 | 2026-11-27 | **Let the Fixer build.** Allowlist `Bash(pwsh -NoProfile -File scripts/build.ps1)` and the same with `-SmokeTest` in `.claude/settings.json`, and add `pwsh` to the guard's read-only allowlist (it's already in the regex). This runs the build in PowerShell 7, where the main session's builds already work, with **no execution-policy bypass and no system change**. *This is expected to work but is untested from a subagent.* Alternatives: `-ExecutionPolicy Bypass` for that one process, or a user-scope `RemoteSigned` policy (a system setting). | Protected settings change | **The Fixer verifying its own corrections** (INC-20261127-02 follow-up). Until then the orchestrator builds after every Fixer change. |
| A16 | 2026-11-27 | **Before the first public push, decide about the commit email:** all 5 commits carry the owner's personal Gmail address as author and committer email (see `git log --format=%ae`). Either accept it as public, or enable GitHub email privacy and use a noreply address for future commits (existing commits keep the address; rewriting history is forbidden). Note that GitHub's "Block command line pushes that expose my email" setting would reject the push with GH007. | Publication of personal data is irreversible | The first push |
| A8 | 2026-11-27 | Decide whether to run unattended sessions with `--permission-mode dontAsk` (see `docs/automation-permissions.md` §6) | Choice of launch mode | Fully unattended runs |

## How the approved remote file should look (for A2)

```json
{ "remote": "origin", "url": "https://github.com/<owner>/<repo>.git", "branches": ["main"] }
```
Save it as `.claude/approved-remote.json`. Only a human should create or change it.
