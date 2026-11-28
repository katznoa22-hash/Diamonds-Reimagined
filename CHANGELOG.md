# Changelog: Diamonds Reimagined

Version milestones of the report (the class has its own history in `docs/cls-changelog.md`). Each entry records only what was actually done and verified.

## V2, in progress (2026-11-28): quantitative analysis and corrections. **Not complete.**
**Done (Noa's work packages and shared tasks)**
- **DDI implemented** in Python (`scripts/ddi/ddi_model.py`, standard library): normalization, C4 evidence shrinkage, gates, weighted sum, intervals, one-at-a-time sensitivity, break-even weights, Monte Carlo first-rank acceptability (ties shared), category pooling.
- **Illustrative evaluation** (`data/scenarios/ddi_illustrative.json`, labelled illustrative everywhere): 5 alternatives (a5 = lab-grown with verified traceability), 6 profiles, scenarios S0–S6. Result, as **method behaviour, not a finding about diamonds**: leadership depends on the profile (a5 leads gift, sustainability, retail; a2 leads symbolic, investment, jeweller), and the information package shifts it on both sides.
- **5 new original figures:** decision matrix, scenarios, sensitivity tornado, rank robustness, LCA system boundaries (conceptual). The DDI structure figure was updated.
- **Chapter numbers generated from the model** (`graphs/ddi-numbers.tex`), so text and model can't drift apart.
- C5 renamed to **Audience acceptance** everywhere.
- **Condensed:** ch. 3 (≈12 → 6 pp), ch. 4 (≈8 → 7), ch. 5, ch. 7; total 77 → 70 pp.
- Class **v0.4.1**: float placement.
- Shared graph style: font fallback, overlap-free status tag.

**Corrections from the quality cycle** (`docs/agent-runs/2026-11-28-v2-qa.md`)
- **INC-20261128-01:** the C4 formula rewarded non-disclosure. Fixed with a min form and a pessimistic floor enforced in code.
- **Red Team RT-14:** the first illustrative design predetermined "a2 leads 5/6". Redesigned symmetrically, and the headline changed.
- Model tie bias in robustness fixed; tornado and figure-label defects fixed.

**Not done / blocked**
- **0 verified sources.** WebSearch works but **WebFetch is denied** (A20), so 130 `\needsource` markers remain. The candidate sources are logged for verification.
- DDI tests written but not installed (`tests/` is protected; A21).
- **Length 70 pp** vs the 30–36 target; ch. 2 (Avital) not condensed.
- **Avital's packages untouched by design:** WP1 technology research, WP4 price graphs, WP5 class design and cover.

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
