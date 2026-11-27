# Diamonds Reimagined

**Assignment 02** · Team `noavital` · Noa & Avital

A modular LaTeX report on **lab-grown diamonds**, covering their technology, their economics, and the decisions they create for buyers and the industry. The design direction is *Ivory Elegance*.

> **Status (2026-11-27, phase 04):** the infrastructure is being aligned with the lecturer's requirements: LuaLaTeX, IEEE, the 8 QA skills, ≥ 25 pages. The report has **not** been written yet; chapter files hold placeholders only. Requirements are in [`PRD.md`](PRD.md), the V1–V4 roadmap in [`PLAN.md`](PLAN.md), open items in [`TODO.md`](TODO.md), and compliance status in [`docs/phase04-compliance.md`](docs/phase04-compliance.md).
>
> ⚠️ The LuaLaTeX build script and the QA skills are **staged for human review** in [`proposals/phase04/`](proposals/phase04/README.md) and not yet active. The current build still uses XeLaTeX.

## Repository layout

| Path | Purpose |
|---|---|
| `PRD.md`, `PLAN.md`, `TODO.md` | Requirements (preliminary), four-version roadmap, open tasks |
| `main.tex` | Report entry point; pulls in the chapters |
| `diamonds.cls` | Custom reusable document class (Ivory Elegance; IEEE bibliography; banner, `ivorytable`, `\ivoryfigure`). History in `docs/cls-changelog.md` |
| `proposals/` | Changes to protected files, staged for human review and `apply.ps1` |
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

Requirements: MiKTeX (**LuaLaTeX**, the official engine, and Biber) and Python 3. Until `proposals/phase04` is applied, `build.ps1` still calls XeLaTeX; the class accepts both.

```powershell
.\scripts\build.ps1          # xelatex -> biber -> xelatex x2, PDF in output/
py -m unittest discover -s tests        # structure and integrity checks
```

`latexmk` is not used because it needs Perl, which isn't installed on this workstation. See `docs/environment-check.md`.

## Multi-agent workflow

See [`docs/multi-agent-workflow.md`](docs/multi-agent-workflow.md).
Automation permissions and safety guards are described in [`docs/automation-permissions.md`](docs/automation-permissions.md).

## Reproducibility rule
Every defect is fixed in the component responsible for it (Skill, CLS, generator, or build script), then regenerated and regression-tested. Output is never patched by hand. See [`docs/reproducibility.md`](docs/reproducibility.md).

## Academic integrity

All research, data, and citations must come from real, verifiable sources. AI-assisted work is documented in `prompts/` and `docs/`. Team contributions are recorded by the team members themselves.
