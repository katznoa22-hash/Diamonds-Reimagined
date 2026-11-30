# Diamonds Reimagined

**Assignment 02** · Group code `noavital` · Noa & Avital

**Official shared repository (public):** https://github.com/katznoa22-hash/Diamonds-Reimagined. This is the single repository for both team members. The collaboration workflow (clone, identity, pull → build → QA → `safe-commit` → `safe-push`, conflicts) is in [`docs/collaboration.md`](docs/collaboration.md).

A modular LaTeX report on **natural and laboratory-grown diamonds**, covering their technology, their economics, their environmental and ethical evidence, and an original multi-criteria decision model, the Diamond Decision Index (DDI). The design direction is *Ivory Elegance*.

> **Status (2026-11-30): V4, final submission.** The final PDF is [`submission/Diamonds-Reimagined-noavital.pdf`](submission/Diamonds-Reimagined-noavital.pdf) (36 arabic-numbered / 40 total pages, 30 verified cited sources). Submission inventory, build, QA and reproducibility instructions: [`SUBMISSION.md`](SUBMISSION.md). Lecturer-requirement traceability: [`docs/assignment-compliance.md`](docs/assignment-compliance.md). Version history: [`PLAN.md`](PLAN.md) (V0–V4) and [`docs/decisions.md`](docs/decisions.md).

## Repository layout

| Path | Purpose |
|---|---|
| `submission/` | The final PDF as submitted (byte-identical to a rebuild; see `SUBMISSION.md`) |
| `PRD.md`, `PLAN.md`, `TODO.md` | Requirements and acceptance criteria, V0–V4 roadmap and status, open tasks |
| `SUBMISSION.md` | Submission inventory, prerequisites, build/QA commands, skills used, reproducibility |
| `main.tex` | Report entry point; pulls in the chapters |
| `diamonds.cls` | Custom reusable document class (Ivory Elegance, v0.6.2; banner, header/footer, `ivorytable`, `\ivoryfigure`, IEEE bibliography). History in `docs/cls-changelog.md` |
| `chapters/` | One `.tex` file per chapter (00–09) |
| `references/` | `references.bib`, `economics.bib`, `environment.bib` (verified sources only) |
| `figures/` | Static images (two public-domain photographs; provenance in `figures/SOURCE.md`) |
| `graphs/` | Generated figures (output of `scripts/graphs/`, never edited by hand) |
| `scripts/` | Build script, safe Git scripts, QA (`scripts/qa/qa.py`), DDI model, graph generators |
| `data/` | Datasets with provenance (Kimberley Process 2024; illustrative DDI scenarios) |
| `prompts/` | Every significant prompt given to the AI assistant, numbered and verbatim |
| `docs/` | Decisions, approvals, agent runs, research registers, compliance matrix |
| `incidents/` | Incident reports from the multi-agent workflow |
| `tests/` | Automated checks (structure, guard, QA, DDI) |
| `proposals/` | Changes to protected files, staged for human review |
| `.claude/agents/` | Subagents: Detector, Fixer, Red Team, Incident Investigator |
| `.claude/skills/` | Skills used: `qa-super`, `qa-bidi`, `qa-table`, `qa-code`, `qa-img`, `qa-typeset`, `qa-infra`, `qa-cls-version`, `build-report`, `log-incident` |
| `output/` | Build output (git-ignored; the submitted copy is in `submission/`) |

## Building the report

Requirements: MiKTeX with **LuaLaTeX** and Biber, and Python 3 with `requirements.txt` (for the figures). Full instructions: [`SUBMISSION.md`](SUBMISSION.md).

```powershell
.\scripts\build.ps1                  # lualatex -> biber -> lualatex x2, PDF in output/
.\scripts\build.ps1 -SmokeTest       # class + IEEE regression fixture
py -B scripts/qa/qa.py super --final # all 8 QA skills; report in output/qa/
py -m unittest discover -s tests     # structure, guard, QA and DDI tests
```

The lecturer's plain sequence (`lualatex main.tex`, `biber main`, `lualatex main.tex` twice) also works from the repository root. `latexmk` is not used because it needs Perl.

## Multi-agent workflow

See [`docs/multi-agent-workflow.md`](docs/multi-agent-workflow.md). Automation permissions and safety guards are described in [`docs/automation-permissions.md`](docs/automation-permissions.md).

## Reproducibility rule
Every defect is fixed in the component responsible for it (Skill, CLS, generator, or build script), then regenerated and regression-tested. Output is never patched by hand. See [`docs/reproducibility.md`](docs/reproducibility.md).

## Academic integrity

All cited sources were opened and checked; claims without a verified source are labelled as assumptions or open questions. AI assistance is disclosed in the report (Chapter 1) and documented in `prompts/` and `docs/`. Team contributions are those recorded in the Git history.
