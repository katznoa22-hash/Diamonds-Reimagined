# Changelog: Diamonds Reimagined

Version milestones of the report (the class has its own history in `docs/cls-changelog.md`). Each entry records only what was actually done and verified.

## V1 (2026-11-27): Expert committee, PRD, first draft
**Added**
- **AI expert committee** (5 role-prompted specialist agents plus the QA Detector) with written memos, recommendations, and 9 recorded disagreements (`docs/committee/`, `docs/agent-runs/2026-11-27-v1-expert-committee.md`).
- **Full PRD** with measurable acceptance criteria for academic quality, originality, evidence, visual quality, technical correctness, and reproducibility.
- **First draft of all chapters:** executive summary; introduction; scientific and technological foundations; market and economics; environment and ethics; decision context and alternatives; **the Diamond Decision Index** (6 criteria, gates, normalization, weighted-sum aggregation, swing weighting, uncertainty handling, V2 quantitative plan); validation methodology; risks and limitations; provisional conclusions.
- **Research infrastructure:** source verification protocol, evidence register (topic level), search plan.
- **First original code-generated figure:** the DDI structure (`scripts/graphs/ddi_structure.py`), plus the shared graph style `ivory_style.py`.
- Class v0.4: `\needsource` evidence markers (counted and logged), `ivorybox` callouts, `cleveref`, `amsmath` load order, `\filepath`, and a ragged table column type.

**Known limitations (honest status)**
- **0 verified sources.** Web access was blocked in this session, so every evidence-dependent claim is marked *[source pending]* (117 at the first build). No citation was invented.
- The draft is about twice the 30–36 page budget, so it must be condensed in V2.
- The DDI is conceptual; the quantitative evaluation is V2 work.

**QA:** see `docs/agent-runs/2026-11-27-v1-qa-checkpoint.md`. The Detector checkpoint found 2 blockers, 8 major, and 9 minor findings; the Fixer cycle and re-verification are recorded there.
