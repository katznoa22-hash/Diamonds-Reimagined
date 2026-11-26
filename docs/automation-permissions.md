# Automation Permissions

> **Current state: see [Phase 03 update](#phase-03-update-2026-11-27) at the end.** Sections 1–8 record the phase 02 configuration as it was built and verified. Where phase 03 changed something, the update section says so.

- **Date:** 2026-11-26
- **Claude Code version:** 2.1.332
- **Prompt:** `prompts/02-safe-automation-permissions.md`
- **Scope:** project only (`.claude/settings.json`, which is meant to be committed). The user-level `~/.claude/settings.json` was read but **not changed**; it holds only `theme` and `autoUpdatesChannel`. No `settings.local.json` exists.

## 1. How it works

Protection comes in three layers, so one failing doesn't leave the project unprotected:

| Layer | Where | What it does |
|---|---|---|
| **Permission rules** | `.claude/settings.json` → `permissions` | Narrow `allow` rules, explicit `ask` rules, and `deny` rules. Precedence is deny > ask > allow. |
| **Guard hook** | `scripts/hooks/guard.py`, run as a `PreToolUse` hook on `Bash\|PowerShell` and on `Write` | Catches destructive commands **anywhere** in a command (including pipelines, chains, and .NET calls), asks before `Write` replaces an existing file, asks for risky git options, and limits read-only agents to an allowlist. It runs directly (`py -I -B`, no shell) and is configured **fail-closed** (`onFailure: block`). |
| **Agent definitions** | `.claude/agents/detector.md`, `red-team.md` | No `Edit`, `Write`, or `NotebookEdit` tools. Shell access goes through the guard's read-only allowlist. A second copy of the guard is set in each agent's own frontmatter as backup. |

Supported rule syntax was checked against the settings schema bundled with Claude Code 2.1.332. It confirmed: `allow`/`ask`/`deny`, `defaultMode`, `disableBypassPermissionsMode`, hook `args` (exec form), `onFailure`, and `${CLAUDE_PROJECT_DIR}` substitution, which was confirmed by a live hook run.

## 2. What runs automatically (no prompt)

| Category | Rules |
|---|---|
| Read project files | `Read(/**)` (project root) |
| Create and edit project files | `Edit(/**)`, which covers Edit, Write, and NotebookEdit. Exceptions are in section 3. |
| Git inspection, in PowerShell and Bash | `git status`, `git log`, `git diff`, `git show`, `git ls-files`, `git rev-parse`, `git check-ignore`, `git branch` / `git branch --list`, `git remote -v` |
| LaTeX build | `.\scripts\build.ps1` and `./scripts/build.ps1`, exactly, with **no** arguments |
| Python tests | `py [-B] -m unittest discover -s tests [-v]`, exactly |

Other read-only tools (Glob, Grep) follow Claude Code's built-in defaults. No rule allows unrestricted `Bash`, `PowerShell`, `Bash(*)`, or `PowerShell(*)`, and a test enforces this.

### Build script review (`scripts/build.ps1`)
- Without `-Clean`, the build only writes inside `output/` (LaTeX and Biber output).
- **`-Clean` deletes files**: everything under `output/` except `.gitkeep`. It was hardened:
  - It refuses to run if `output` is a junction or symbolic link. Verified: a junction to an outside folder was refused, and the outside file survived.
  - It deletes only regular files whose resolved path is inside `<repo>\output\`, and skips links.
- `-Clean` therefore needs approval (`ask` rule) and is blocked for read-only agents.
- The LaTeX engine itself runs with MiKTeX `ShellCommandMode = Restricted` (restricted `\write18`) and `AllowUnsafeOutputFiles = false`.

## 3. What still needs human approval

| Requirement | How it's enforced |
|---|---|
| **File deletion** | Denied outright (see section 4). A human must delete files manually. `build.ps1 -Clean` needs approval. |
| **Destructive overwrites** | The guard asks before **`Write` replaces an existing file**. `git checkout`, `git restore`, `git stash`, `git rebase`, `git merge`, `git mv`, `Move-Item`, `Copy-Item`, `Rename-Item`, `Set-Content`, and `Out-File` all need approval. |
| **Changes to safety or automation config** | `Edit(/.claude/**)`, `Edit(/scripts/**)`, `Edit(/tests/**)`, `Edit(/.git/**)`, and `Edit(/CLAUDE.md)` need approval. Scripts and tests are included because the build and tests run automatically: changing them changes what runs without a prompt. |
| **External uploads and network** | `git push`, `gh`, `WebFetch`, `Artifact`, the Claude Docs MCP server, `Invoke-WebRequest`/`iwr`, `Invoke-RestMethod`/`irm`, `curl`, `wget`, `Start-BitsTransfer`, `Send-MailMessage` |
| **Software installation** | `winget`, `choco`, `scoop`, `pip` / `py -m pip`, `npm`, `npx`, `miktex`, `mpm`, `initexmf`, `Install-Module`, `Install-Package` |
| **Global configuration** | `git config`, `setx`, `Set-ItemProperty`, `New-ItemProperty`, `Set-ExecutionPolicy`, `Start-Process` |
| **History changes** | `git commit`, `git tag`, `git branch -d/-D`, `git remote add/set-url` |
| **Risky git options** | The guard asks when a git command uses `--output` (writes a file), `--no-index` (reads outside the repo), or `--ext-diff` |
| **Access outside the project** | Claude Code's default behavior: file tools prompt for paths outside the working directory. Nothing here allows it. |
| **Anything not listed** | `defaultMode: default`, so every unlisted shell command prompts |

## 4. What is denied (blocked even if approved)

| Category | Rules (PowerShell and Bash) plus guard patterns |
|---|---|
| Deletion | `Remove-Item`, `ri`, `rm`, `rmdir`, `rd`, `del`, `erase`, `Clear-Content`, `Clear-Item`, `shred`, `unlink`. The guard also catches these inside pipelines and chains, plus `[IO.File]::Delete()`, `.Delete()`, `os.remove`, `shutil.rmtree`, `Remove-ItemProperty`, `Format-Volume`. |
| Git destruction | `git clean`, `git reset --hard`, `git push --force` / `-f` / `--force-with-lease` / `+refspec` |
| Permission bypass | `claude --dangerously-skip-permissions`; `disableBypassPermissionsMode: "disable"` |
| Secrets | `Read` and `Edit` of `.env`, `.env.*`, `*.pem`, `*.key`, `credentials*.json` |

## 5. Read-only agents (Detector, Red Team)

- **Tools:** `Read, Grep, Glob, Bash, PowerShell`, with no Edit, Write, or NotebookEdit.
- **Shell allowlist** (enforced by the guard when `agent_type` is `detector` or `red-team`). The whole command must match one of these, optionally after a single `cd <this project> && ` prefix:
  - the build without `-Clean`, including `powershell -File scripts/build.ps1`
  - `py [-B] -m unittest discover -s tests [-v]`
  - `git status|log|diff|show|ls-files|rev-parse|check-ignore`, without `--output`, `--ext-diff`, `--no-index`, `-c`, `--exec`, or shell metacharacters
  - `git branch` (list forms only) and `git remote -v`
- Everything else is **denied, not prompted**, so a person can't approve a write by accident.
- `fixer` and `incident-investigator` are not restricted by the allowlist; they go through the normal rules.

## 6. Verification results

| Check | Result |
|---|---|
| Settings JSON parses | ✅ |
| Guard pipe-tests (17 + 9 cases) | ✅ All expected decisions. One gap was found and fixed: `[IO.File]::Delete()` was not caught at first. |
| Live hook in the main session: `Remove-Item output\nonexistent-probe-file.txt` | ✅ Blocked: `[guard] blocked destructive operation (deletion cmdlet)` |
| `build.ps1 -Clean`, normal case | ✅ Removed the probe file, kept `.gitkeep`, rebuilt the PDF |
| `build.ps1 -Clean` with `output` as a junction (scratch copy) | ✅ Refused; the outside file survived |
| **Detector**, live run | ✅ `git status` ran. **Blocked:** `echo >> output/…`, `sed -i … main.tex`, `cp … chapters/…`, `py -c`, `git diff --output=…`. No files were created. |
| **Red Team**, live run | ✅ `unittest` and `git log` ran; `mv` was blocked. The agent declined one write probe on its own ("Never modify files"). |
| Audit log | ✅ Every agent call was logged with the correct `agent_type` and the expected decision |
| Test suite (`tests/test_guard.py` + `tests/test_structure.py`) | ✅ 26 tests: 25 passed, 1 skipped (the final-build placeholder check) |
| Prompt 01 saved exactly | ✅ Byte-identical (2,378 characters, matching SHA-256) to the original prompt text in the conversation |

**Agent probe details:**
- The first probe showed that **subagents get the Bash tool, not PowerShell**, in this version, even when the frontmatter lists `PowerShell`. The allowlist was extended to Bash forms and the probes were re-run.
- The audit log shows the guard was triggered through the **project-level hook**, with `agent_type` set correctly. **No calls came from the frontmatter hooks**, so that backup layer is unverified. They may only load after Claude Code restarts.

## 7. Limitations (not guaranteed)

1. **Command matching works on text.** Deny rules and guard patterns can be bypassed in principle, for example with `powershell -EncodedCommand`, `cmd /c`, aliases, or a deletion inside a script file. Such commands aren't allow-listed, so they **prompt**; they aren't silently run. The real control is the human reviewing each prompt.
2. **Human approval is the last line of defense.** An approved prompt runs the command. Approving "always allow" adds a rule to `settings.local.json` and can widen access.
3. **The agent restriction depends on `agent_type`.** It relies on Claude Code including `agent_type` in hook input, which was confirmed live in 2.1.332. If a future version drops that field, the read-only restriction would **stop working**, and the frontmatter backup is unverified. **Re-run the probe after every Claude Code update** (section 8).
4. **No OS-level sandbox** is configured. Allowed commands run with the user's full file-system rights.
5. **Automatic builds and tests run project code.** They are only as safe as `scripts/` and `tests/`; editing those now needs approval.
6. **Overwrites through `Edit`** (replacing text in place) are allowed, by design, as routine editing. Recovery depends on Git and Claude Code checkpoints (`/rewind`). **There are no commits yet**, so Git can't restore anything.
7. **Settings from other scopes** (user or local settings, CLI flags) can add `allow` rules. Deny rules in this file still win over those.
8. **`disableBypassPermissionsMode`** is set at project level. Whether a project file can block a `--dangerously-skip-permissions` launch was **not tested**, because that would mean launching in bypass mode.
9. **The audit log** (`output/guard-audit.log`, not tracked by Git) can contain command text. Token-like strings are masked, but other sensitive text typed into a command would be logged.
10. **The guard's patterns may also block harmless commands.** Bare words like `rm` or `del` anywhere in a shell command are blocked, even inside a commit message.

## 8. Re-verification procedure
After any Claude Code update, or any change to the agents or settings:
1. `py -m unittest discover -s tests -v`
2. Run the `detector` agent with a probe such as `echo probe >> output/detector-probe.txt` and confirm it is **blocked**.
3. Check `output/guard-audit.log`: agent calls should show `detector` or `red-team` with `deny` or `allow-readonly`.

---

## Phase 03 update (2026-11-27)

- **Prompt:** `prompts/03-autonomous-workflow.md`
- **Decisions:** D21–D32 in `docs/decisions.md`
- **Evidence:** `docs/agent-runs/2026-11-26-permission-probes.md`
- **Deferred items:** `docs/approval-queue.md`

### U1. What changed

| Area | Phase 02 | Phase 03 |
|---|---|---|
| Git staging, fetch, pull | asked | **automatic:** `git add *`, `git fetch`, `git fetch origin`, `git pull --ff-only [origin *]` |
| Commits | asked | **automatic via `.\scripts\safe-commit.ps1 -Message '…'` / `-MessageFile output\…`**; raw `git commit` still asks |
| Push | asked | **automatic via `.\scripts\safe-push.ps1` only**, and only once a human has approved a remote; raw `git push` asks |
| Read-only git | status, log, diff, show, ls-files, rev-parse, check-ignore, branch, remote -v | adds rev-list, merge-base, blame, shortlog, describe, remote get-url |
| Integrity check | — | **automatic:** `py [-B] scripts/check_repo.py --all \| --staged` |
| Graph scripts | — | **automatic:** `py [-B] scripts/graphs/*`, with a static screen by the guard (asks if the script uses subprocess, network, file-deletion, eval/exec, and so on) |
| Protected edits (ask) | `.claude/**`, `scripts/**`, `tests/**`, `.git/**`, `CLAUDE.md` | `.claude/**`, `scripts/*.ps1`, `scripts/*.py`, `scripts/hooks/**`, `scripts/githooks/**`, `tests/**`, `.git/**`, **`.gitignore`**, `CLAUDE.md`. Only `scripts/graphs/**` (and other subfolders) became editable automatically. |
| File-tool guard | `Write` only (overwrite → ask) | `Write\|Edit\|NotebookEdit`, adding role separation and the Assignment 01 block |
| New denials | — | forced branch deletion, `push --delete`/`:ref`/`--mirror`/`--prune`, `filter-branch`/`filter-repo`, `update-ref -d`, `reflog expire`, `gc --prune`, identity overrides, `gh repo delete\|edit\|archive\|rename`, `--visibility`, `gh api …collaborators`, credential-store reads, Assignment 01 paths |
| New asks | — | `git branch -d/-m`, `commit --amend/--no-verify`, `rebase`, `cherry-pick`, `revert`, `switch`, `remote remove` |

No protection was removed. The only narrowing is the `scripts/**` ask rule (D24), which was replaced by explicit protection of every safety script.

### U2. Push safeguards (`scripts/safe-push.ps1`)
In order, the script stops at the first check that fails:
1. **Approved destination.** `.claude/approved-remote.json` must exist. That file is human-controlled, because `.claude/**` edits ask. The remote's fetch and push URLs must both equal the approved URL.
2. The branch must be in the approved list, with no detached HEAD, no uncommitted tracked changes, and no unresolved conflicts.
3. **Teammates' work is preserved:** after `git fetch`, the remote branch must be an ancestor of `HEAD` (fast-forward only). Otherwise the push stops and tells you to run `git pull --ff-only`. If the branches diverged, a human merges.
4. **Identity:** every outgoing commit must be authored by the configured `user.email`.
5. `check_repo.py` runs on the outgoing range and on all tracked files, then the unit tests, then the LaTeX build.
6. `git push --no-follow-tags <remote> HEAD:refs/heads/<branch>`: never forced, no tags, no deletes.

Live result: with no approved remote, it exits with code 3: `safe-push: REFUSED - no approved remote is configured …`.

### U3. Commit safeguards (`scripts/safe-commit.ps1`)
- Requires a subject line of 12–100 characters and rejects vague subjects (`wip`, `update`, `fix`, …).
- Refuses if `GIT_AUTHOR_*` or `GIT_COMMITTER_*` overrides are set, or if `user.name`/`user.email` are missing. It commits with the configured identity and never uses `--author` or `--no-verify`.
- Commits only what is already staged. It refuses if anything has unresolved conflicts.
- Runs `check_repo.py --staged`, the unit tests, and (if `.tex`, `.cls`, or `.bib` files are staged) the LaTeX build.

### U4. Role separation (enforced by the guard using `agent_type`)

| Agent | File tools | Shell |
|---|---|---|
| detector, red-team | **denied**, and they have no Write/Edit tools | read-only allowlist (build, tests, `check_repo`, read-only git) |
| incident-investigator | **only inside `incidents/`** | read-only allowlist |
| fixer | allowed (with the normal asks) | normal rules, **except** git add/commit/push/pull/fetch/merge/checkout/switch/restore/stash/tag/remote and the safe-* scripts, which are **denied** |
| main session | normal rules | normal rules; commits and pushes through the safe-* scripts |

For Detector and Red Team, the frontmatter backup hook (mode `readonly`) is now **verified active** (Run 3 in the evidence file). They are protected by two independent hook layers.

### U5. Verification (actual results)

| Check | Result |
|---|---|
| `tests/` suite (`test_guard.py` + `test_structure.py`) | ✅ 33 tests, 32 passed, 1 skipped (final-build placeholder check) |
| `check_repo.py --all` | ✅ after fixing P6/P7 (evidence file) |
| Live: `git branch -D probe-nonexistent-branch` | ✅ denied by guard |
| Live: `.\scripts\safe-push.ps1` | ✅ exit 3, stays local |
| Live agents (Run 3) | ✅ red-team: push, fetch, and `py -c` write denied by both hook layers; fixer: `git add` denied; detector, red-team, and investigator ran only allowed commands; all write probes were refused (by the guard or by the agent itself) |
| Prompts 01 and 02 saved exactly | ✅ byte-identical to the conversation originals (2,378 and 1,789 characters; SHA-256 prefixes `FCF6D943A0CA8EF7`, `29C098AA0D027624`) |
| LaTeX build | ✅ `build.ps1`: 8-page PDF; only warning is the expected empty bibliography |
| Initial commit through `safe-commit` | ✅ `f7f1e6f` "Initialize Diamonds Reimagined project with safe automation workflow": 45 files. The script ran `check_repo --staged` (OK, 45 files), the tests (33, OK, 1 skipped), and the build before committing. Author is the configured identity. Message file was removed afterwards. Working tree clean; no remote configured. |

### U6. Unattended operation
- **`denyInsteadOfPrompting`** (never wait for a prompt) is **not read from project settings**, only from user settings, `--settings`, or managed settings, according to the bundled 2.1.332 schema. Setting it would be a user-level (global) change, so it wasn't done.
- **`dontAsk` mode** auto-denies anything not pre-approved instead of prompting. It is a valid `defaultMode`, but it **wasn't set** in the project file, because then nobody could approve the remaining ask operations interactively (D30).
- **Recommended for unattended runs:** start the session with `claude --permission-mode dontAsk`. Allowed operations run, and everything else is denied and should be logged to `docs/approval-queue.md`. *This launch mode was not tested in this session.*
- The policy for handling approvals during a run is in `CLAUDE.md` under "Autonomous execution policy".

### U7. Updated limitations
Phase 02 limitations 1–10 still apply, with these changes:
- **#3 (`agent_type` dependency), improved:** the frontmatter backup hooks are now verified active for Detector and Red Team. Investigator and fixer restrictions still rely on `agent_type` alone.
- **#6 (no Git history), resolved** once the initial commit exists.
- **New: graph screening reads code as text only.** A script could hide behaviour in ways the pattern check doesn't recognize (string tricks, or imports through allowed modules). Review graph code before committing it.
- **New: approved-remote trust.** `safe-push` trusts `.claude/approved-remote.json`. Its protection depends on the `.claude/**` ask rule and on a human checking the URL.
- **New: the fast-forward check uses the last fetch.** A teammate can push between the fetch and the push. Git then rejects the non-forced push, so no work is lost, but the push fails and has to be retried.
- **New: commit-message heuristic.** For commit commands, literal message text (in single quotes, or double quotes without `$` or a backtick) is ignored by the deletion patterns. Commands chained after the message are still checked.
- **New: identity checks compare emails.** A contributor with several emails would need `safe-push` to be adjusted (approval required).
- **Not live-tested:** the guard's Write/Edit decisions for agents (agents refused before calling tools); covered by unit tests. Also the `dontAsk` launch mode.
