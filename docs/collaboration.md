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
4. **Identity, local to this repository.** Use your own name, and preferably your GitHub noreply address so it isn't shown publicly:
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
- Agree who owns which chapter file (`chapters/NN-*.tex`) for each version (V1–V4), and record it in `PLAN.md` when it's decided. Not decided yet.
- `diamonds.cls`, `scripts/`, and the QA skills are shared infrastructure. Announce changes before making them, and bump the class version (`docs/cls-changelog.md`).
- Commit and push small, frequent changes.

## Contribution record
Each person's contribution is whatever their own commits in `git log` show. No contribution is recorded for anyone who didn't make it.
