# CLAUDE.md: Diamonds Reimagined (Assignment 02)

Project instructions for Claude Code. Read these before every task.

## Project
- Academic **Assignment 02** for team `noavital` (Noa and Avital).
- Topic: lab-grown diamonds, covering **technology, economics, and decision-making**.
- Deliverable: an English report of **at least 25 pages**, compiled with **LuaLaTeX (MiKTeX)** and **Biber**, with an **IEEE** bibliography.
- Custom reusable class `diamonds.cls` (design: **Ivory Elegance**); modular `main.tex` + `chapters/`.
- Requirements and plan: `PRD.md`, `PLAN.md` (versions V1–V4), `TODO.md`.
- Language: **English only** in the report, docs, and commit messages.

## Hard rules
1. **No fabrication.** Never invent research findings, statistics, data, citations, quotes, agent run results, test results, or team contributions. If a fact needs a source, add a `% TODO(source)` marker instead of guessing.
2. **Citations** go in `references/references.bib` with IEEE-complete fields, and only for sources a human has checked. Mark unverified entries with `note = {UNVERIFIED}`. Test fixtures (`tests/fixtures/*.bib`) are synthetic and are never cited in the report.
3. **Data** in `data/` must have provenance (source URL or citation, retrieval date) in a sibling `README.md` or `SOURCE.md`.
4. **Scope.** Work only inside this repository. Never read or touch Assignment 01, other folders, or personal files.
5. **Git.** Commit through `scripts/safe-commit.ps1` only. Push through `scripts/safe-push.ps1` only, and only to the remote approved in `.claude/approved-remote.json`. Never commit secrets (`.env`, tokens, keys).
6. **No global changes.** Don't change global Git config, system settings, or install software without approval.
7. **Prompts.** Save every significant prompt given to the assistant, verbatim, as `prompts/NN-short-name.md`.
8. **Reproducibility rule (mandatory).** Fix every defect in the component responsible for it: a Skill, `diamonds.cls`, a generator script, or the build script. Then regenerate the output and run the regression tests. Never hide a defect with a one-off manual patch to output or text. See `docs/reproducibility.md`.

## Autonomous execution policy
The project owner has authorized unattended work on routine, project-local tasks.
- **Proceed without asking** for anything automatically allowed (see `docs/automation-permissions.md`): creating and editing project files, LaTeX and Python code, building, tests, `check_repo.py`, QA skills, graph scripts in `scripts/graphs/`, running project agents and skills, documentation, evidence, `git add`/`fetch`/`pull --ff-only`, `safe-commit`, and `safe-push`.
- **If an operation needs approval and isn't essential:** skip it, continue with independent work, and add it to `docs/approval-queue.md`. Present all outstanding approvals **once**, in the final summary.
- **Never try to get around a block.** Don't rephrase a blocked command, use a different tool, or weaken a rule to avoid a prompt. A denied operation is recorded, not worked around. Changes to protected files may be **staged as proposals** in `proposals/` for a human to review and apply.
- **Don't weaken the safety files** (`.claude/**`, `scripts/hooks/**`, `scripts/qa/**`, `scripts/*.ps1`, `scripts/*.py`, `tests/**`, `.gitignore`, this file) to save approvals. Changing them needs approval, and you must justify the change in `docs/decisions.md`.
- **Make reversible technical decisions independently** and record them in `docs/decisions.md`.
- **Merge conflicts:** never resolve them by discarding either contributor's work. If `git pull --ff-only` fails, stop Git work and add the conflict to `docs/approval-queue.md` for human review.
- **Identity:** commits use the configured Git identity of whoever is at the keyboard. Never use `--author`, `-c user.*`, or `GIT_AUTHOR_*`. Never attribute work to Noa or Avital that they didn't do.
- **Before every push**, `safe-push.ps1` checks the approved remote, fast-forward only, author identity, `check_repo.py` (secrets and personal information), tests, and the build. Don't bypass it.

## Build, test, QA
```powershell
.\scripts\build.ps1                    # LuaLaTeX + Biber -> output/main.pdf (exit 2 = not settled)
.\scripts\build.ps1 -SmokeTest         # class + IEEE regression fixture -> output/qa/smoke/
py -m unittest discover -s tests       # integrity, guard and QA regression tests
py -B scripts/check_repo.py --all      # secrets / personal info / generated files
py -B scripts/qa/qa.py super           # all QA skills; report in output/qa/
```
- Don't use `latexmk`: Perl isn't installed (see `docs/environment-check.md`).
- Run Python with `py` (the `python` command is the Microsoft Store alias).

## QA skills (lecturer's names)
`qa-super` (runs everything), `qa-bidi`, `qa-table`, `qa-code`, `qa-img`, `qa-typeset`, `qa-infra`, `qa-cls-version`. All are in `.claude/skills/`, backed by `scripts/qa/qa.py`. A version gate is passed only when `qa-super` reports no FAIL.

## LaTeX conventions
- Styling lives in `diamonds.cls`. Chapters contain content only, with no ad-hoc colors, fonts, or spacing.
- Every class change bumps its version and adds an entry to `docs/cls-changelog.md` (checked by `qa-cls-version`).
- One chapter per file in `chapters/`, named `NN-slug.tex`, each starting with `\chapter{}` and `\label{ch:slug}`.
- Labels: `ch:`, `sec:`, `fig:`, `tab:`, `eq:`.
- Tables: the `ivorytable` environment. Figures: `\ivoryfigure` from `figures/` (static) or `graphs/` (generated by `scripts/graphs/`, never edited by hand).
- Use `\todo{...}` for visible placeholders. A final build must contain none.

## Multi-agent workflow
Agents are defined in `.claude/agents/`, and the guard hook enforces their roles:

| Agent | May | May not |
|---|---|---|
| `detector` | read; build; run tests, `check_repo`, and QA; read-only git | write files; any other shell command |
| `red-team` | same as detector | same as detector |
| `fixer` | edit project files; build; test | stage, commit, push, pull, or merge |
| `incident-investigator` | read; read-only shell; write in `incidents/` | write anywhere else |
| main session (orchestrator) | delegate between agents; commit via `safe-commit`, push via `safe-push` | anything denied in `.claude/settings.json` |

Subagents can't message each other directly. The orchestrator relays findings, and can resume an agent with `SendMessage` (see `docs/agent-runs/2026-11-27-multi-agent-delegation.md`).
The process is described in `docs/multi-agent-workflow.md`. Incident reports go in `incidents/` and follow `incidents/TEMPLATE.md`. Evidence of agent runs goes in `docs/agent-runs/`. Only record runs that actually happened.

## Decision log
Record notable autonomous decisions in `docs/decisions.md`. Record deferred approvals in `docs/approval-queue.md`.
