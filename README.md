# Diamonds Reimagined

**Assignment 02** · Group code `noavital` · Noa & Avital

**Official shared repository (public):** https://github.com/katznoa22-hash/Diamonds-Reimagined. This is the single repository for both team members. The collaboration workflow (clone, identity, pull → build → QA → `safe-commit` → `safe-push`, conflicts) is in [`docs/collaboration.md`](docs/collaboration.md).

A modular LaTeX report on **lab-grown diamonds**, covering their technology, their economics, and the decisions they create for buyers and the industry. The design direction is *Ivory Elegance*.

> **Status (2026-11-28): V2 in progress.** The DDI is implemented in Python, with illustrative scenarios, sensitivity and robustness analysis, and five new original figures. A Red Team / Detector / Fixer cycle resolved a method defect (INC-20261128-01). Still **0 verified sources** (WebFetch denied), and Avital's work packages are open. Compliance: [`docs/assignment-compliance.md`](docs/assignment-compliance.md).
>
> **Previous status (2026-11-27): V1 first draft complete.** AI expert committee, full PRD, a first draft of all ten chapters, and the conceptual Diamond Decision Index (DDI) are done. The report compiles with LuaLaTeX. **Important:** V1 was written without web access, so it has **0 verified sources**, and every evidence-dependent claim is marked *[source pending]*. Research verification is the first V2 task. Version history: [`CHANGELOG.md`](CHANGELOG.md). **Next: V2** (work packages for Noa and Avital in `PLAN.md`). See [`PRD.md`](PRD.md), the V1–V4 roadmap in [`PLAN.md`](PLAN.md), open items in [`TODO.md`](TODO.md), and the evidence in [`docs/agent-runs/2026-11-27-final-infrastructure-verification.md`](docs/agent-runs/2026-11-27-final-infrastructure-verification.md).
>
> **Second workstation (e.g. Avital):** see [`docs/workstation-setup.md`](docs/workstation-setup.md) and `requirements.txt`.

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

Requirements: MiKTeX (**LuaLaTeX** and Biber) and Python 3 with `requirements.txt` (matplotlib, numpy, pandas; needed only for graphs).

```powershell
.\scripts\build.ps1 -SmokeTest   # class + IEEE regression fixture
py -B scripts/qa/qa.py super     # all 8 QA checks; report in output/qa/
```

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
