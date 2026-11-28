# Assignment Compliance Matrix (requirements traceability)

Updated **2026-11-28 (V2, prompt 08)**. Status: ✅ met and verified · ⚠️ partly met / pending · ❌ not met. The evidence column names the file or command that verifies the row. Values come from actual runs in this session; see `docs/agent-runs/2026-11-28-v2-*.md`.

| # | Lecturer requirement | Implementation | Verification (actual) | Status |
|---|---|---|---|---|
| L1 | ≥ 25 pages, English | `main.tex` + `chapters/` | Build log: **70 pages** (2026-11-28); qa-bidi PASS (no RTL text) | ✅ minimum met; ⚠️ above the 30–36 quality target |
| L2 | LuaLaTeX compilation | `scripts/build.ps1` (LuaLaTeX + Biber) | `output/main.log` line 1: `This is LuaHBTeX, Version 1.24.0 (MiKTeX 25.12)`; qa-typeset PASS | ✅ |
| L3 | Custom reusable CLS | `diamonds.cls` v0.4 (palette, title banner, headers and footers, `ivorytable`, `\ivoryfigure`, `ivorybox`, `\needsource`, `L{}`, `\filepath`) | qa-cls-version PASS; `docs/cls-changelog.md` | ✅ (v0.5 design work, WP5, is Avital's) |
| L4 | Modular `main.tex` + chapter files | 10 chapter files in `chapters/` | qa-infra PASS (all inputs tracked) | ✅ (2 superseded stubs await deletion by a human, A17) |
| L5 | `PRD.md`, `PLAN.md`, `TODO.md`, `README.md` | Repository root | qa-infra PASS (required files) | ✅ |
| L6 | IEEE bibliography | biblatex `style=ieee`, Biber; `references/*.bib` | IEEE smoke test (3 synthetic fixture entries) builds settled. **0 verified sources** in the report so far. | ⚠️ the style works; **no real citations yet** (WebFetch blocked, A20) |
| L7 | Original illustrations, graphs, tables, formulas | `scripts/graphs/` (6 figures: DDI structure, decision matrix, scenarios, tornado, robustness, LCA boundaries); `ivorytable` tables; DDI equations in ch. 6 | qa-img PASS (all graphs declared by a generator); figures inspected as rendered | ✅ (price-comparison graphs need verified data, WP4 Avital) |
| L8 | Professional headers and footers | `fancyhdr` styling in `diamonds.cls` | Rendered PDF inspected by the Detector | ✅ |
| L9 | Reproducible builds | `build.ps1`, `requirements.txt`, tracked inputs, graph generators with declared `OUTPUTS` | qa-infra PASS; **clean-clone build not yet run** (A12) | ⚠️ |
| L10 | Shared GitHub repository | `origin` = `https://github.com/katznoa22-hash/Diamonds-Reimagined.git`; `.claude/approved-remote.json`; `scripts/safe-push.ps1` | **First push 2026-11-28** through `safe-push.ps1`: 8 commits, branch `main` created on the remote, head `c66c76b`; `git log origin/main` confirms it, and 150 files are tracked on the remote | ✅ (Avital's collaborator access is a human step, A3) |
| L11 | Actual multi-agent orchestration | Detector, Fixer, Red Team, Incident Investigator, role-prompted specialists | `docs/agent-runs/` (real runs, prompts 02–08) | ✅ |
| L12 | Saved prompts and skill files | `prompts/01`–`08`; `.claude/skills/` (8 QA skills + 2) | qa-infra PASS (contiguous prompt numbering, skill frontmatter) | ✅ |
| L13 | The 8 QA skills exist **and run** | qa-super, qa-bidi (lecturer: "qa-BiDi"), qa-table, qa-code, qa-img, qa-typeset, qa-infra, qa-cls-version | All 8 invoked through the Skill tool and executed on 2026-11-28; final `qa-super` 0 FAIL (`docs/agent-runs/2026-11-28-v2-qa.md` §1) | ✅ (gap: the skills don't catch several defect classes; proposals Q1–Q8) |
| L14 | Reproducibility rule (fix in the Skill or CLS, never by hand) | `docs/reproducibility.md`; `CLAUDE.md` rule 8 | V2 examples: the font fallback chain in the shared graph style (recurring glyph defect); the model's tie handling; class line breaking | ✅ in practice |

## Open items blocking full compliance
- **L6:** verified sources need WebFetch (A20) or human verification of the candidate lists in `docs/research/verified/`.
- **L9:** a clean-clone build (A12, human command).
- **WP1, WP4, WP5:** Avital's work packages (technology research, price graphs, class design, cover).
