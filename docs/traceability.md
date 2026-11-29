# Traceability: Requirements → Implementation → Verification

> **V4 gate check (2026-11-29, prompt 17):** every row below was re-verified for the final version: the tests it names pass in the full suite (`py -m unittest discover -s tests`: OK, 1 skipped), `check_repo.py --all` passes, `qa-infra` passes, and the configuration rows are unchanged since their recorded evidence. The clean-clone build is recorded in `docs/agent-runs/2026-11-29-clean-clone.md`.

**Key:**
- P1, P2, P3 refer to `prompts/01-…`, `02-…`, and `03-…`.
- **Tests** are in `tests/`.
- **Evidence** is in `docs/agent-runs/2026-11-26-permission-probes.md`.

| Req | Requirement | Implementation | Verification |
|---|---|---|---|
| P1-1 | Separate from Assignment 01 | New empty folder and repository | `docs/environment-check.md`; guard denies Assignment 01 paths (`TestFiles.test_assignment01_paths_denied`) |
| P1-2/3 | Toolchain and Git identity verified, no secrets shown | `docs/environment-check.md` | Manual check, recorded |
| P1-5/7 | Directory structure, modular LaTeX, custom class | folders, `main.tex`, `chapters/`, `diamonds.cls` | `test_structure.py`; `build.ps1` |
| P1-8 | Multi-agent infrastructure | `.claude/agents/*`, `.claude/skills/*`, `incidents/TEMPLATE.md` | `TestStructure.test_agents_defined_with_frontmatter`; Runs 1–3 |
| P1-9, P2, P3 | Prompts saved exactly | `prompts/01..03` | Byte comparison (`automation-permissions.md` §6 and U5) |
| P2 | Project-level permissions, no unrestricted shell | `.claude/settings.json` | `TestSettings.test_no_unrestricted_shell` |
| P2 | Deny destructive commands | deny rules + guard `DESTRUCTIVE` | `TestDestructiveDenied`; live `Remove-Item` and `git branch -D` probes |
| P2 | `build.ps1 -Clean` safe | link/junction refusal, path check | junction test in a scratch copy (§6) |
| P2, P3-5 | Detector and Red Team cannot modify files | no write tools; guard read-only allowlist (two layers) | `TestReadOnlyAgents`; Runs 2–3 |
| P3-1 | Routine operations automatic | allow rules | Live: build, tests, `check_repo`, and git status/add in this session |
| P3-2 | Automatic git status, diff, fetch, add, commit, pull | allow rules, `safe-commit.ps1` | `TestMainSessionNotOverBlocked`; initial commit made with `safe-commit` |
| P3-2 | Push only to the approved repository, with pre-push checks | `safe-push.ps1` + `.claude/approved-remote.json` | Live: exit 3 with no approved remote. The positive path is untested: no remote exists yet. |
| P3-2 | Preserve identity, no fabricated contributions | guard identity denials; safe-commit/safe-push identity checks | `TestDestructiveDenied` (identity cases) |
| P3-2 | Merge conflicts deferred | `--ff-only` pulls; safe-* refuse on conflicts; `CLAUDE.md` policy | Configuration review (no conflict has happened yet) |
| P3-3 | Block or ask for history rewriting, branch deletion, repository administration, installs, uploads, personal files | deny and ask rules + guard | `TestDestructiveDenied`, `TestAsk`, `TestSettings.test_required_denies` |
| P3-3 | No bypass mode | `disableBypassPermissionsMode` | `TestSettings.test_bypass_disabled` (launch not tested) |
| P3-4 | Unattended operation, consolidated approvals | `CLAUDE.md` policy; `docs/approval-queue.md` | Queue maintained (A1–A8) |
| P3-5 | Role separation | guard `agent_type` policy | `TestRoleSeparation`; Run 3 (fixer `git add` denied) |
| P3-6 | Documentation and evidence | `CLAUDE.md`, `docs/*`, `docs/agent-runs/*` | `test_structure.py` required-files check |
| P3-7 | Initial checkpoint after review | `check_repo.py --all`, `.gitignore` review, `safe-commit` | Commit `f7f1e6f` (45 files; checks passed inside `safe-commit`) |
