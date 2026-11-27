# Decision Log

Notable decisions made during the project, with their reasons. All of them can be reversed.

| # | Date | Decision | Rationale |
|---|---|---|---|
| D1 | 2026-11-26 | Default branch is `main`, set for this repo only with `git init -b main` | Modern convention; global Git config left untouched |
| D2 | 2026-11-26 | Build with `scripts/build.ps1` (xelatex → biber → xelatex ×2), not latexmk | latexmk needs Perl, which isn't installed |
| D3 | 2026-11-26 | Build output goes to `output/` (git-ignored) | Keeps the source tree clean and keeps build artifacts out of Git |
| D4 | 2026-11-26 | Chapters are pulled in with `\include` (not `\input`) | Lets the team use `\includeonly` to compile one chapter at a time |
| D5 | 2026-11-26 | Class `diamonds.cls` is based on `report`, A4, 11pt, one-sided | Chapter-based academic report |
| D6 | 2026-11-26 | Ivory Elegance palette: ivory `#FBF8F0` page, ink `#2B2A28` text, champagne `#B08D57` accent, taupe `#8A8178`, pearl `#EDE7DA` | Warm, restrained luxury look that suits the diamond theme. A `print` option switches to a white page. |
| D7 | 2026-11-26 | Fonts: TeX Gyre Pagella (serif body), TeX Gyre Heros (sans), with Georgia/Calibri fallbacks | Elegant Palatino-style body text, freely licensed, ships with MiKTeX |
| D8 | 2026-11-26 | biblatex `authoryear` style with Biber | Standard for economics and social-science writing |
| D9 | 2026-11-26 | Chapter outline: Introduction, Technology, Economics, Decision-Making, Conclusion | Follows the stated focus areas. **Provisional; the team should confirm it.** |
| D10 | 2026-11-26 | Tests use `unittest`, not pytest | pytest isn't installed, and installing it would change the system Python |
| D11 | 2026-11-26 | Agents: read-only detector and red-team; fixer can edit the repo; investigator can write only to `incidents/` | Least privilege: the agents that find problems can't change files |
| D12 | 2026-11-26 | No initial commit was made | Committing was not requested. The team should review the scaffold first. |
| D13 | 2026-11-26 | Permissions are project-level (`.claude/settings.json`); user settings untouched | Shared with the team; no global change |
| D14 | 2026-11-26 | A Python `PreToolUse` guard hook backs up the permission rules, fail-closed | Rules match command prefixes only; the hook also catches pipelines, chains, and .NET deletes |
| D15 | 2026-11-26 | The build and tests are allowed only as exact commands; `-Clean` needs approval | Exact matching stops extra arguments from changing what runs |
| D16 | 2026-11-26 | `build.ps1 -Clean` refuses links/junctions and paths outside `output/` | Prevents deleting outside the project through a planted junction |
| D17 | 2026-11-26 | Edits to `.claude/`, `scripts/`, `tests/`, `CLAUDE.md`, `.git/` need approval | They control what runs automatically and the safety rules themselves |
| D18 | 2026-11-26 | Detector/Red Team: write commands are denied, not prompted | A human can't approve a write by mistake; matches the agents' read-only role |
| D19 | 2026-11-26 | Agent tool lists include `Bash` (and `PowerShell`) | Verified that subagents receive Bash, not PowerShell, in Claude Code 2.1.332 |
| D20 | 2026-11-26 | Guard decisions logged to `output/guard-audit.log` (git-ignored), tokens masked | Evidence for incident investigation |
| D21 | 2026-11-27 | Local commits are automatic only through `scripts/safe-commit.ps1`; raw `git commit` still asks | The script checks identity, staged-file integrity, tests, and (for TeX changes) the build before committing |
| D22 | 2026-11-27 | Pushes are automatic only through `scripts/safe-push.ps1`, only to the remote in `.claude/approved-remote.json`, fast-forward only; raw `git push` asks | Meets the "approved repository only" and "preserve teammates' work" requirements. The approval file is human-controlled because `.claude/**` edits are protected. |
| D23 | 2026-11-27 | `git add`, `git fetch`/`fetch origin`, and `git pull --ff-only` are automatic; merges, rebases, and non-ff pulls ask | A fast-forward can never lose work. Divergence and conflicts go to a human. |
| D24 | 2026-11-27 | Edit protection narrowed from `scripts/**` to `scripts/*.ps1`, `scripts/*.py`, `scripts/hooks/**`, `scripts/githooks/**`; `tests/**` stays protected | Lets graph scripts in `scripts/graphs/` be written automatically while keeping every safety script and test protected. Graph runs are statically screened (D29). |
| D25 | 2026-11-27 | The guard enforces roles by `agent_type`: detector/red-team no file writes; investigator writes only in `incidents/`; fixer can't change version-control state | Separates detection, correction, review, and investigation at the tool level, not only in prompts |
| D26 | 2026-11-27 | Identity overrides denied (`--author`, `-c user.*`, `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); safe-push refuses outgoing commits by another author | Prevents fabricated contributions |
| D27 | 2026-11-27 | Denied: forced branch deletion, remote ref deletion, mirror push, `filter-branch`/`filter-repo`, `update-ref -d`, `reflog expire`, `gc --prune`, and repository delete/edit/visibility/collaborator changes. Asks: `branch -d`, amend, rebase, cherry-pick, revert | Prevents history rewriting and repository administration by automation |
| D28 | 2026-11-27 | Denied: reads of credential stores (`~/.ssh`, `.git-credentials`, gh config, `.claude/.credentials.json`) and any path or command naming "Assignment 01" | Protects unrelated personal files and the out-of-scope assignment |
| D29 | 2026-11-27 | `py scripts/graphs/*` is automatic, but the guard asks if the script uses non-plotting capabilities | Supports original figure generation without a general Python-execution permission |
| D30 | 2026-11-27 | Project `defaultMode` stays `default`. Unattended sessions should be started with `--permission-mode dontAsk` (deferred decision A8). | `denyInsteadOfPrompting` isn't read from project settings. A project-wide `dontAsk` would stop the owner from approving anything interactively. |
| D31 | 2026-11-27 | `scripts/check_repo.py` scans for secrets, email addresses, personal home paths, credential file types, generated files, and files over 5 MB; the personal path was removed from docs | Pre-commit/pre-push integrity gate; privacy of a future public or shared repository |
| D32 | 2026-11-27 | Plotting libraries not installed; deferred (A4) | Software installation needs approval and isn't needed until graphs are made |
| D33 | 2026-11-27 | The class accepts any Unicode engine (`\RequireTUTeX`): LuaLaTeX is official, XeLaTeX produces a warning | The class becomes LuaLaTeX-ready now without breaking the allowed XeLaTeX build until `build.ps1` is migrated |
| D34 | 2026-11-27 | biblatex `style=ieee,sorting=none` with Biber | Official IEEE requirement; numeric citations in order of first use |
| D35 | 2026-11-27 | Protected changes (build script, skills, tests, `CLAUDE.md`, guard, settings) staged in `proposals/phase04/` with a human-run `apply.ps1` | The session was in `dontAsk` mode; `CLAUDE.md` forbids working around blocks |
| D36 | 2026-11-27 | Skill proposals staged in `proposals/phase04/claude-skills/`, not in a `.claude/` path | Claude Code denies writes to any `.claude` path, even inside `proposals/` (observed) |
| D37 | 2026-11-27 | The 8 QA skills share one standard-library backend (`scripts/qa/qa.py`), with one subcommand per skill | One tested implementation; skills stay thin and readable; read-only except `output/qa/` |
| D38 | 2026-11-27 | The IEEE smoke test uses **synthetic, explicitly labelled** bib entries in `tests/fixtures/` | IEEE formatting must be tested with real citations, but no real source may be cited without verification |
| D39 | 2026-11-27 | The proposed build loops LuaLaTeX until settled (at most 5 passes) and exits with code 2 when not settled | Detector finding F3: the old build reported success on unsettled builds |
| D41 | 2026-11-27 | `diamonds.cls` stays editable without approval. Lua-code risk (RT-01) is handled by a guard check before builds, safe-commit, and safe-push | An `ask` rule on the class would stop the Fixer from fixing class defects and break the reproducibility rule |
| D42 | 2026-11-27 | `proposals/**` gets no `ask` rule. Instead, `apply.ps1` refuses to run unless `proposals/phase04` is committed and unchanged (RT-05) | Staging proposals has to stay possible in `dontAsk` mode; the commit pins exactly what was reviewed |
| D43 | 2026-11-27 | `qa-bidi` (the lecturer's name) is interpreted as: no RTL text and no bidi control characters in this English-only report | The report language is English only; stray Hebrew or RTL marks are the realistic bidi defect for this team |
| D44 | 2026-11-27 | Class v0.3: fonts are detected with `\IfFontExistsTF`, the fallback warns, unicode-math uses Pagella Math, the bibliography is printed only when something is cited, and `\nocite` is wrapped rather than patched | Detector F1/F4/F6/F7 and incidents INC-20261127-01/02; verified by rebuild and Detector re-check |
| D45 | 2026-11-27 | `scripts/graphs/env_check.py` verifies the plotting stack through the allowed graph route. It renders only a synthetic test figure to `output/qa/` and declares `OUTPUTS = []`. | A direct `py -c "import …"` isn't allowlisted; this is a real graph-toolchain test, screened by the guard, and it produces no report content |
| D46 | 2026-11-27 | `requirements.txt` pins the verified versions (matplotlib 3.11.2, numpy 2.5.5, pandas 3.1.1); `docs/workstation-setup.md` documents the second workstation | Both workstations produce the same graphs |
| D47 | 2026-11-27 | The 15 qa-code long-line warnings are accepted for now | They sit in protected safety files; a cosmetic change doesn't justify an approval cycle |
| D48 | 2026-11-27 | Proposed fix for the Fixer's build (A15): `pwsh` (PowerShell 7), **not** `-ExecutionPolicy Bypass` or a system policy change | No security setting is relaxed; it uses the same PowerShell the main session already builds with |
| D49 | 2026-11-27 | The approved remote is the **public** repository `katznoa22-hash/Diamonds-Reimagined`, replacing the earlier plan for a private one (owner decision, prompt 06) | The audit was run to public-publication standard, covering history as well as the current files |
| D50 | 2026-11-27 | No push before the owner decides about the email in the commit metadata (A16) | Pushing to a public repository can't be undone. The owner's authorization assumed an audit that passes, and this is a personal-data finding. Permissions blocked the push anyway. |
| D51 | 2026-11-27 | The final report PDF goes in a tracked folder (e.g. `report/`) at V4; `output/` stays ignored | `.gitignore` allows PDFs outside `output/` (verified) while build files stay excluded |
| D52 | 2026-11-27 | The literature review is integrated into thematic chapters, **plus** a standalone *Evidence Base and Critical Review* section in V2 | Three committee members asked for a central review-method section independently; it can only be written once sources are verified |
| D53 | 2026-11-27 | Chapter architecture: 00 summary, 01 intro, 02 technology, 03 economics, 04 environment and ethics, 05 alternatives, 06 DDI, 07 validation, 08 risks, 09 conclusions | Follows the prompt's 12 items. "Alternative evaluation" is ch. 5; the literature review is per D52 |
| D54 | 2026-11-27 | V1 proceeds without web research: claims are marked `\needsource`, and research moves to V2 (A19) | WebSearch was denied; routing around it through a subagent would bypass the permission decision |
| D55 | 2026-11-27 | The 78-page draft is condensed to the 30–36 page budget in V2 (WP6); only duplicate disclaimers are removed in V1 | Condensing works best after verified evidence shows which material earns its place |
| D56 | 2026-11-27 | The 25-page minimum counts arabic-numbered pages only (working assumption, PRD OQ4) | Conservative reading of the requirement |
| D57 | 2026-11-27 | Committee members are role-prompted general-purpose agents, not new `.claude/agents/` definitions, and the report calls the committee an **AI** expert committee | `.claude/` is protected; the Detector flagged (M2) that the text implied human experts |
| D58 | 2026-11-27 | The C5 "consumer preferences" criterion is redefined as audience acceptance, and C6 as pessimistic value retention | Decision-science disagreements DG4/DG5: avoids counting the same thing twice |
| D40 | 2026-11-27 | Agent Teams not enabled; delegation tested through orchestrator relay plus `SendMessage` resume | `ListAgents` showed no teammates. Enabling the experimental feature needs a protected settings change and a restart (A13) |
