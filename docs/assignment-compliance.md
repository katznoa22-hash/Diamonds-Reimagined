# Assignment Compliance Matrix (lecturer requirements → evidence)

Updated **2026-11-30 (V4 submission closure, prompt 19)**. Audited against the original lecturer documents, read from the team's local copies (not committed; copyright of the lecturer):
- **EX02** = *BIU26-27-A-ex02-pdf-via-LaTex-print* (Assignment 02 brief, 5 pp., Dr. Yoram Segal, November 2026);
- **MA** = *Multi-Agent-With-Claude* (L04 lecture summary, pp. 34–37);
- **RB** = *preparation-report-book* ("From Problem to PDF: The Professional Preparatory Report", 97 pp., textbook).

Type: **M** mandatory · **E** excellence · **R** recommended (guidance) · **P** project rule. Status: PASS · PARTIAL · N/A (not chosen / not applicable).

| # | Requirement | Source | Type | Evidence | Status |
|---|---|---|---|---|---|
| 1 | Length ≥ 25 pages in English (or 15 mixed) | EX02 §2, Table 1 | M | 36 arabic-numbered / 40 total pages, English; `qa-typeset` | PASS |
| 2 | Content: images, graphs, summaries, text, tables | EX02 §2, Table 1 | M | 10 figures (8 generated + photographs + 4Cs), 4 tables, executive summary | PASS |
| 3 | At least one image, one table, one formula | EX02 §2, Table 1 | E | Figures 2.1/4.1/5.1, Table 3.1, DDI equations (ch. 6, 9 equations) | PASS |
| 4 | Structure: chapters, table of contents, IEEE bibliography | EX02 §2, Table 1 | M | 10 chapter files; `\tableofcontents`; biblatex IEEE, 30 cited sources | PASS |
| 5 | Professional footer and banner | EX02 §2, Table 1 | E | `diamonds.cls`: cover banner, `fancyhdr` header/footer | PASS |
| 6 | Design through a CLS | EX02 §2, Table 1; §3.2 | M | `diamonds.cls` v0.6.3 (custom, reusable); `qa-cls-version` | PASS |
| 7 | Full BiDi, Hebrew + English | EX02 §2, Table 1 | E | Report deliberately English-only (CLAUDE.md); `qa-bidi` checks for no RTL | N/A (not chosen) |
| 8 | Compiler LuaLaTeX via MiKTeX | EX02 §3.1 | M | `main.log`: LuaHBTeX 1.25.7 (MiKTeX 26.5) on Avital's workstation, LuaHBTeX 1.24.0 (MiKTeX 25.12) on Noa's (V4 maintenance build); `scripts/build.ps1` | PASS |
| 9 | Folder: `main.tex`, chapter `.tex`, `.cls`, `PRD.md`, `PLAN.md`, `TODO.md`, root `README.md` | EX02 §3.3 | M | All tracked at `origin/main`; `qa-infra` | PASS |
| 10 | Workflow steps 1–8 (folder, PRD, PLAN, TODO, QA skills, prompt engineering, run–check–fix, save all files incl. `.pdf`) | EX02 §4 | M | `PRD.md`, `PLAN.md`, `TODO.md`; 8 QA skills; `prompts/01–19`; `submission/` PDF | PASS |
| 11 | Iron rule: never fix text directly; every fix through a Skill or the CLS | EX02 §4 (red box) | M | CLAUDE.md rule 8; `docs/reproducibility.md`; fixes in class (v0.4–v0.6.2), generators, QA skills; D69, D86, D101 | PASS |
| 12 | Attach the list of Skills used, including the Skill files | EX02 §5 | M | `SUBMISSION.md` §4 (list); `.claude/skills/*/SKILL.md` (10 files, tracked) | PASS |
| 13 | The 8 recommended QA skills (qa-super, qa-BiDi, qa-table, qa-code, qa-img, qa-typeset, qa-infra, qa-cls-version) | EX02 §5, Table 2 | R (recommended list) | All 8 implemented (`scripts/qa/qa.py`) and run; `--final` 0 FAIL | PASS |
| 14 | Shared GitHub repository for the group, with all sources (`.tex`, `.cls`, `.bib`) | EX02 §6 | M | `katznoa22-hash/Diamonds-Reimagined`; both students push (Noa 11, Avital ≥ 9 commits) | PASS |
| 15 | Repository contains documentation (README, TODO, PLAN, PRD) | EX02 §6 | M | Tracked at `origin/main` | PASS |
| 16 | Repository contains the final PDF | EX02 §6 | M | `submission/Diamonds-Reimagined-noavital.pdf` (tracked; `output/` remains git-ignored) | PASS |
| 17 | Repository contains the list of Skills used | EX02 §6 | M | `SUBMISSION.md` §4 | PASS |
| 18 | Re-running lualatex on the submitted files gives the same PDF | EX02 §6 ("Important" box) | M | Deterministic PDF on a given toolchain. V4 closure: byte-identical `250BAB70…8AE7B2` across days, folders, the lecturer's sequence and a clean clone (Avital's toolchain). V4 maintenance build `CB148314…BDE21F` (Noa's toolchain; LuaHBTeX 1.24.0), identical across two consecutive rebuilds (`docs/agent-runs/2026-11-30-v4-closure-noa.md`). Byte identity across different TeX versions is **not** claimed (`SUBMISSION.md` §5) | PASS (same toolchain) |
| 19 | Compile sequence lualatex → biber → lualatex ×2 | EX02 §7 | R | Works verbatim from the root; `build.ps1` runs the same sequence | PASS |
| 20 | Topic: practical, professional | EX02 §2 (recommendation box) | R | Decision report on natural vs laboratory-grown diamonds | PASS |
| 21 | Multi-agent collaboration (subagents, teams, cross-session messaging) | MA §11 | R (lecture guidance) | Detector/Fixer/Red Team/Incident Investigator subagents; orchestrator relay and `SendMessage` (`docs/agent-runs/2026-11-27-multi-agent-delegation.md`); Agent Teams not enabled (A13) | PASS (subagents and relay) |
| 22 | Preparatory-report planning tools (WBS, RACI, Gantt), flagship article | RB (chapters on planning) | R (textbook) | Not required by EX02; the report uses alternatives, a decision matrix, validation and risks (ch. 5–8) and a per-chapter critical literature review | N/A (not required) |
| 23 | Verified sources, AI disclosure, no placeholders | P (PRD EV1–EV10) | P | 0 markers, 30 sources, disclosure in ch. 1, `--final` 0 FAIL | PASS |
| 24 | Red Team, incidents, prompts saved | P (prompt 04) | P | `docs/agent-runs/`, `incidents/` (6), `prompts/` | PASS |

## Accepted limitations (not mandatory)
- A24: USGS MCS 2026 data not obtained; not used.
- Economic assumptions A1–A8 remain labelled assumptions; DDI on illustrative inputs; human expert review not performed.
- BiDi excellence criterion not chosen (English-only report).
