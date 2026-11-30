# Shared Collaboration Workflow (Noa and Avital)

- **Repository (public):** https://github.com/katznoa22-hash/Diamonds-Reimagined
- **Group code:** `noavital` · Assignment 02
- **Branch:** `main` (the only branch approved for `safe-push`)

Each contributor works on **their own workstation**, with **their own GitHub account** and **their own Git identity**. A commit's author is whoever actually made it. Never commit under the other person's name (`CLAUDE.md`, identity rule).

## One-time setup: Avital's workstation
1. **Access:** Noa adds Avital's GitHub account as a collaborator (*Settings → Collaborators*). A public repository can be read by anyone, but pushing needs collaborator access.
2. **Tools:** follow `docs/workstation-setup.md` (Git, MiKTeX with LuaLaTeX, Python 3, `py -m pip install --user -r requirements.txt`).
3. **Clone:**
   ```powershell
   git clone https://github.com/katznoa22-hash/Diamonds-Reimagined.git
   cd Diamonds-Reimagined
   ```
4. **Identity, local to this repository.** Use your own name and email. (For this project the owners decided on 2026-11-29 to keep their existing addresses in the commit metadata, D95; a GitHub noreply address is the privacy-preserving alternative for new setups.)
   ```powershell
   git config user.name  "<your GitHub username>"
   git config user.email "<id>+<username>@users.noreply.github.com"
   ```
5. **Verify** with the checks in `docs/workstation-setup.md` (build, smoke test, tests, `qa-super`).
6. **Claude Code:** the project's `.claude/settings.json`, guard hook, agents, skills, and `.claude/approved-remote.json` come with the repository, so the same protections apply on both machines. Claude Code may ask you to trust the folder on first use.

## Every work session
```powershell
git pull --ff-only                   # 1. get the other person's work first
# ... work (Claude Code or by hand) ...
.\scripts\build.ps1                  # 2. regenerate
py -B scripts/qa/qa.py super         # 3. QA gate: 0 FAIL
git add <files>                      # 4. stage only your own changes
.\scripts\safe-commit.ps1 -Message 'Describe what changed and why'
.\scripts\safe-push.ps1              # 5. checks, then a normal fast-forward push
```

## When the push is refused
- **"the remote has commits you do not have":** run `git pull --ff-only`, then `safe-push` again.
- **`git pull --ff-only` fails (the branches diverged):** **stop.** Don't force anything, and don't discard either person's work. Merge by hand (`git pull --no-rebase`, resolve, keep both contributions), or ask the other person. Record the conflict in `docs/approval-queue.md`. Automation never resolves conflicts.
- **"outgoing commits not authored by the current contributor":** you are pushing someone else's unpushed commits. Let the author push them.

## Avoiding conflicts
- Agree who owns which work package for each version and record it in `PLAN.md`. Decided in V2 (`PLAN.md`, "V2 work plan"), then changed by the owners in prompt 13 (D82); the V3–V4 split is recorded below.
- `diamonds.cls`, `scripts/`, and the QA skills are shared infrastructure. Announce changes before making them, and bump the class version (`docs/cls-changelog.md`).
- Commit and push small, frequent changes.

## Contribution record
Each person's contribution is whatever their own commits in `git log` show. No contribution is recorded for anyone who didn't make it.

### Division of work by version (compiled 2026-11-30, prompt 21, from `git log` and the prompt headers)

| Version | Noa (`katznoa22-hash`) | Avital (`Avital Adler`) | Evidence |
|---|---|---|---|
| V0 infrastructure | Project set-up, guard hook, safe Git scripts, QA skills, shared GitHub repository (prompts 01–06) | — | `f7f1e6f`, `26ccd1e`, `2538a08`, `546de1e`, `00c620e`, `2487d61`; prompts 01–06 "on Noa's computer" |
| V1 committee, PRD, draft | Expert committee, PRD, first draft (prompt 07) | — | `ee1b7f3` |
| V2 content and model | DDI implementation, economics and environment sources (WP2), V2 release (prompts 08, 10–13) | WP1 technology sources, Chapter 2, guard-hook fix (prompt 09) | Noa: `c66c76b`, `6a62720`, `5f166a2`, `ea10773`; Avital: `4a0f846`. Reallocation of the remaining V2 work to Noa: prompt 13, D82 |
| V3 Red Team, incidents | — | Red Team review, two incidents, corrections, privacy decisions, clean clone (prompts 14–16) | `cb435ff`, `aff1fdd`, `73a80e6`, `cc0ff99` |
| V4 final report | Final audit and closure patch on Noa's workstation (prompts 20–21) | Final report, visuals, editorial polish, submission package (prompts 17–19) | Avital: `a59d9da`, `1dd4c07`, `4334a8c`, `725d38c`, `4ab2dbc`; Noa: the prompt-21 commits |

**Commit counts up to `4ab2dbc`:** Noa 11, Avital 10. The work was split by phase rather than shared within each phase. Noa led V0–V2 and Avital led V3–V4.

**Two-way synchronisation:**
- Noa's local reflog shows `pull --ff-only` fast-forwards to Avital's commits `4a0f846` (2026-11-29) and `4ab2dbc` (2026-11-30).
- Prompt 14 records Avital syncing with `origin/main` and verifying Noa's V2 release `ea10773` before starting V3.
- Avital's reflog is on her workstation and was not inspected here.
