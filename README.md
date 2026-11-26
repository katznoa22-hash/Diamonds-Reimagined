# Diamonds Reimagined

**Assignment 02** · Team `noavital` · Noa & Avital

A modular LaTeX report on **lab-grown diamonds**, covering their technology, their economics, and the decisions they create for buyers and the industry. The design direction is *Ivory Elegance*.

> **Status:** Project initialized. The report has not been written yet. Chapter files hold placeholders only.

## Repository layout

| Path | Purpose |
|---|---|
| `main.tex` | Report entry point; pulls in the chapters |
| `diamonds.cls` | Custom document class (Ivory Elegance styling) |
| `chapters/` | One `.tex` file per chapter |
| `figures/` | Static images (photos, diagrams) |
| `graphs/` | Generated plots (output of `scripts/`) |
| `scripts/` | Build script and data/plot generation code |
| `data/raw/`, `data/processed/` | Source data, and cleaned data, with provenance noted |
| `references/` | `references.bib`, only for sources the team has checked |
| `prompts/` | Prompts given to the AI assistant, saved for transparency |
| `docs/` | Process documentation (environment, decisions, workflow) |
| `tests/` | Automated checks (structure, build, integrity) |
| `incidents/` | Incident reports from the multi-agent workflow |
| `output/` | Compiled PDF (git-ignored) |
| `.claude/agents/` | Subagent definitions: Detector, Fixer, Red Team, Incident Investigator |
| `.claude/skills/` | Project skills: `build-report`, `log-incident` |

## Building the report

Requirements: MiKTeX (XeLaTeX and Biber) and Python 3.

```powershell
.\scripts\build.ps1          # xelatex -> biber -> xelatex x2, PDF in output/
py -m unittest discover -s tests        # structure and integrity checks
```

`latexmk` is not used because it needs Perl, which isn't installed on this workstation. See `docs/environment-check.md`.

## Multi-agent workflow

See [`docs/multi-agent-workflow.md`](docs/multi-agent-workflow.md).
Automation permissions and safety guards are described in [`docs/automation-permissions.md`](docs/automation-permissions.md).

## Academic integrity

All research, data, and citations must come from real, verifiable sources. AI-assisted work is documented in `prompts/` and `docs/`. Team contributions are recorded by the team members themselves.
