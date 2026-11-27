# PRD: Diamonds Reimagined (preliminary)

> **Status: preliminary (prompt 04, statuses updated in prompt 05, 2026-11-27).** The full PRD will be developed by the expert committee in **V1**. This version fixes the official requirements and the scope only. It contains **no research findings**.

## 1. Product
An English-language academic report, *Diamonds Reimagined: Technology, Economics, and Decision-Making*, for Assignment 02 by team `noavital` (Noa and Avital). It is built as a reproducible LaTeX project.

## 2. Official requirements (lecturer)

| ID | Requirement | Acceptance criterion | Status (2026-11-27) |
|---|---|---|---|
| R1 | English final report, **≥ 25 pages** | Final PDF page count ≥ 25 (checked by `qa-typeset`) | ❌ placeholder report: 8 pages |
| R2 | **LuaLaTeX** compilation with MiKTeX | Build log starts with `This is LuaHBTeX`; build script calls `lualatex` | ✅ verified 2026-11-27: `This is LuaHBTeX, Version 1.24.0 (MiKTeX 25.12)`, settled in 2 passes |
| R3 | Custom reusable CLS template | `diamonds.cls`, versioned, no styling in chapters | ✅ v0.3 (TeX Gyre fonts now actually loaded: INC-20261127-01) |
| R4 | Modular project: `main.tex` + chapter files | `\include`d chapters in `chapters/` | ✅ |
| R5 | IEEE bibliography style | `biblatex` `style=ieee` with Biber | ✅ `biblatex-ieee` v1.4g; the IEEE smoke test (3 synthetic fixture citations) builds settled, and qa-typeset checks its `.bbl` |
| R6 | Professional banner, footer, tables, figures, **original Python-generated graphs** | Class provides banner, footer, `ivorytable`, `\ivoryfigure`; graphs come from `scripts/graphs/` | ⚠️ banner and footer compile; `ivorytable`/`\ivoryfigure` defined but not yet used in any compiled document; plotting stack installed and render-tested (`scripts/graphs/env_check.py`); no report graphs yet (V2) |
| R7 | `PRD.md`, `PLAN.md`, `TODO.md`, root `README.md` | Files exist and are current | ✅ preliminary |
| R8 | Actual multi-agent collaboration | Recorded real runs in `docs/agent-runs/` | ✅ Detector → Fixer → Detector chain with a regression and its fix (`docs/agent-runs/2026-11-27-multi-agent-delegation.md`). Relay is through the orchestrator; Agent Teams are not enabled (A13). |
| R9 | Separate Detector and Fixer agents | `.claude/agents/detector.md`, `fixer.md`, roles enforced by the guard | ✅ |
| R10 | Automated Red Team review | `red-team` agent runs at milestones | ✅ proposal review run in phase 04: 15 findings, verdict "ready with fixes" (same record, §4) |
| R11 | Incident investigations | `incidents/INC-*.md` | ✅ INC-20261127-01 (silent font fallback), INC-20261127-02 (Fixer build regression) |
| R12 | Saved numbered prompts and actual Skill files | `prompts/NN-*.md`; `.claude/skills/*/SKILL.md` | ✅ prompts 01–05; 8 QA skills installed and invoked (Skill tool → `qa-cls-version` PASS; `qa-super` 0 FAIL) |
| R13 | Reproducible compilation from the complete source files | A fresh clone builds with one command | ⚠️ qa-infra: all build inputs tracked. Clean-clone build: see the prompt 05 evidence §6. |

## 3. Scope of content (to be refined in V1)
1. **Technology:** how lab-grown diamonds are made (HPHT, CVD), their properties, and how they're identified.
2. **Economics:** market structure, cost and price dynamics, natural versus lab-grown supply.
3. **Decision-making:** an *original* decision model for consumers and/or industry actors.

Every factual claim needs an IEEE citation to a checked source. Data needs recorded provenance (`CLAUDE.md` rules 1–3).

## 4. Non-goals
No fabricated data or citations. No content copied from Assignment 01.

## 5. Quality gates
- **Detector → Fixer → regression** on every change.
- **Red Team** at each version milestone.
- **QA skills** (`qa-super` and its sub-skills) must report no FAIL before a version is tagged.
- **Reproducibility rule** (`docs/reproducibility.md`): defects are fixed in the responsible Skill or CLS, then regenerated and regression-tested, never patched by hand in the output.

## 6. To be produced in V1
An expert committee (domain, economics, decision science, typesetting) will review this PRD and replace it with the full version: research questions, chapter-level requirements, source plan, the decision-model specification, and page budget by chapter.
