# PRD: Diamonds Reimagined (V1, expert committee edition)

- **Version:** V1, 2026-11-27 (supersedes the preliminary PRD from prompt 04)
- **Prepared by:** the V1 expert committee (AI agents; see `docs/agent-runs/2026-11-27-v1-expert-committee.md`) and the orchestrator
- **Status:** approved as the working PRD for V2. The owners can amend it.

## 1. Purpose
An original, publication-quality preparatory report in English on natural and laboratory-grown diamonds, combining technology, economics, and strategic decision-making. It must go **beyond a descriptive review** by contributing an evidence-based decision framework, the **Diamond Decision Index (DDI)**.

**Central research question:** *How should consumers and business decision-makers evaluate natural and laboratory-grown diamonds in a rapidly changing technological and economic market?*

**Sub-questions:** SQ1 technology (equivalence and measurable differences); SQ2 economics (prices, margins, resale, and their dynamics); SQ3 sustainability and ethics (what the evidence supports); SQ4 decision (how to combine all of these transparently per stakeholder).

## 2. Stakeholders and users
Readers: course lecturer and examiners. Modelled decision-makers: consumers (engagement ring, gift, investment-motivated purchase) and businesses (retailer assortment, jeweller sourcing). See `chapters/05-alternatives.tex`.

## 3. Official requirements (lecturer)

| ID | Requirement | Status at V1 | Status at V4 (2026-11-29) |
|---|---|---|---|
| R1 | English, ≥ 25 substantive pages | Draft is 78 pages; it must be **condensed** to the page budget (Q4) | ✅ 36 arabic-numbered pages (VQ5 30–36), English only |
| R2 | LuaLaTeX with MiKTeX | ✅ `LuaHBTeX 1.24.0` | ✅ LuaHBTeX 1.25.7 (MiKTeX 26.5) |
| R3 | Custom reusable CLS | ✅ `diamonds.cls` v0.4 | ✅ v0.6.0 (`docs/cls-changelog.md`) |
| R4 | Modular `main.tex` + chapters | ✅ 10 chapter files | ✅ 10 chapter files (00–09) |
| R5 | IEEE bibliography | ✅ configured; 0 cited sources so far (research blocked) | ✅ IEEE; 30 verified cited sources |
| R6 | Banner, footer, tables, figures, original Python graphs | ⚠️ 1 code-generated figure, 4 tables; data graphs come in V2 | ✅ 8 code-generated figures plus the cover emblem, all from `scripts/graphs/` (`qa-img`) |
| R7 | PRD, PLAN, TODO, README | ✅ | ✅ |
| R8–R11 | Multi-agent collaboration, Detector/Fixer, Red Team, incidents | ✅ in use (`docs/agent-runs/`, `incidents/`) | ✅ six incidents, all resolved or accepted; Red Team at every gate |
| R12 | Numbered prompts, Skill files | ✅ prompts 01–07, 8 QA skills | ✅ prompts 01–17, 8 QA skills |
| R13 | Reproducible compilation | ⚠️ inputs tracked (qa-infra); clean-clone check pending (A12) | ✅ clean clone verified at `73a80e6` (D96) and at the V4 commit `a59d9da` |

## 4. Report architecture (committee-adapted)

| # | Chapter (file) | Content | Owner role |
|---|---|---|---|
| — | Executive Summary (`00-abstract`) | Question, approach, contribution, provisional conclusions | Orchestrator |
| 1 | Introduction and Problem Definition (`01-introduction`) | Context, question, contribution, evidence policy, review approach | Orchestrator |
| 2 | Scientific and Technological Foundations (`02-technology`) | Diamond types, natural formation, HPHT, CVD, treatment, properties, grading, identification; review agenda | Materials science |
| 3 | Market and Economic Analysis (`03-economics`) | Value chain, structure, cost drivers, price dynamics, margins, resale, consumer value; V2 analysis plan | Economics |
| 4 | Environmental and Ethical Assessment (`04-environment-ethics`) | Footprints, LCA boundaries, certification schemes, labour/community, greenwashing, evidence tiers | Economics/ethics |
| 5 | Decision Context and Alternatives (`05-alternatives`) | Stakeholders, purposes, four alternatives, the trade-off structure | Decision science |
| 6 | The Diamond Decision Index (`06-ddi`) | Six criteria, normalization, gates, aggregation, weighting, uncertainty, V2 quantitative plan | Decision science |
| 7 | Implementation and Validation Methodology (`07-validation`) | Face validity, consistency tests, robustness, user-study design, reproducibility | Decision science |
| 8 | Risk Analysis and Limitations (`08-risks-limitations`) | Evidence, model, market, use risks; limitations | Orchestrator |
| 9 | Conclusions and Recommendations (`09-conclusions`) | Provisional findings, weight-independent recommendations | Orchestrator |
| — | IEEE References | biblatex `style=ieee` | — |

**Committee adaptations (documented in decisions D52–D53):**
1. The critical literature review is **integrated into thematic chapters** (each ends with a Critical Review Agenda), **plus** a short standalone section, *Evidence Base and Critical Review* (2–3 pages), to be written in V2 once sources are verified. Three experts asked for this independently.
2. "Alternative evaluation" (prompt item 7) is chapter 5 *Decision Context and Alternatives*.

## 5. The Diamond Decision Index (original contribution)
- **Alternatives:** natural; natural with enhanced traceability; laboratory-grown HPHT; laboratory-grown CVD (`ch:alternatives`).
- **Criteria:** C1 purchase cost (point-in-time); C2 physical quality (residual quality within the specification, including treatment disclosure); C3 certification and traceability (including ethical provenance, open issue OQ1); C4 environmental evidence (performance shrunk toward a conservative default in proportion to evidence weakness); C5 audience acceptance (redefined from "consumer preferences" to avoid double counting with the weights); C6 economic uncertainty and resale (pessimistic value retention).
- **Method:** gates first (for example a minimum certification level), then target-based or ordinal normalization, then a weighted sum as the transparent baseline. Swing weighting is the primary elicitation method. Weights are **stakeholder inputs labelled illustrative or elicited, never facts**.
- **V2 quantitative plan:** 5 scenarios; one-at-a-time weight perturbation with break-even weights; Monte Carlo over weights; rank stability; graphs (tornado, rank-stability heatmap, and more): `sec:ddi-v2-plan`.

## 6. Measurable acceptance criteria (V4 unless stated otherwise)

### Q1 Academic quality
| ID | Criterion | Target |
|---|---|---|
| AQ1 | Each sub-question SQ1–SQ4 answered explicitly in the conclusions | 4/4 |
| AQ2 | Each thematic chapter contains a critical review (sources compared and conflicts named), not just a summary | 3/3 chapters (2–4) |
| AQ3 | Every chapter cross-references the DDI criteria it informs | 100 % of chapters 2–4 |

### Q2 Originality
| ID | Criterion | Target |
|---|---|---|
| OR1 | DDI fully specified: criteria, indicators, normalization, gates, aggregation, weighting | Complete in `ch:ddi` |
| OR2 | Quantitative DDI evaluation with ≥ 3 stakeholder profiles × ≥ 3 scenarios | V2 |
| OR3 | Sensitivity analysis reports break-even weights and rank stability | V2 |

### Q3 Evidence integrity (citation-integrity expert, EV1–EV10)
| ID | Criterion | Target |
|---|---|---|
| EV1 | `\needsource` markers | V1 baseline **117** → V2 lower than V1 → V3 ≤ 5 → **V4 0** |
| EV2 | Quantitative figures traceable to the evidence register | 100 % |
| EV3 | Verified cited sources | V2 ≥ 15 · V3 ≥ 25 · **V4 ≥ 30** |
| EV4 | Peer-reviewed or institutional (Tiers 1–4) | **≥ 18**, of which ≥ 10 peer-reviewed |
| EV5 | Topic coverage | ≥ 2 Tier 1–4 sources per priority topic |
| EV6 | Industry and news share | ≤ 40 % (news ≤ 10 %); no figure from Tier 5–6 alone |
| EV7 | Citation hygiene | 0 cited `UNVERIFIED`; 100 % `urldate` on `@online` |
| EV8 | Red Team spot check of verified rows per gate | ≥ 5 rows, 0 mismatches |
| EV10 | AI-assistance disclosure | Present |

### Q4 Visual quality (editorial expert, A-criteria)
| ID | Criterion | Target |
|---|---|---|
| VQ1 | Overfull boxes | **0** (V1: 4) |
| VQ2 | Text colour contrast against the page | ≥ 4.5:1 for all text (V1: taupe 3.60, champagne 2.91 fail; V2 class task) |
| VQ3 | Graphs | 100 % original, code-generated vector PDFs using `scripts/graphs/ivory_style.py` |
| VQ4 | Caption placement | tables above, figures below (class-enforced) |
| VQ5 | Page budget | 30–36 arabic-numbered pages (≥ 25 required); V1 draft 78 → condense |
| VQ6 | Text-block line length | 60–80 characters (V2 class task) |

### Q5 Technical correctness
| ID | Criterion | Target |
|---|---|---|
| TC1 | `qa-super` | 0 FAIL at every gate; `--final` 0 FAIL at V4 |
| TC2 | Undefined references or citations; rerun requests | 0 |
| TC3 | DDI formulas consistent with the implementation in `scripts/` | Verified by tests in V2 |

### Q6 Reproducibility
| ID | Criterion | Target |
|---|---|---|
| RP1 | Clean-clone build with one command | Pass (A12) |
| RP2 | Every graph regenerated by its declared generator | `qa-img` PASS |
| RP3 | Every dataset has provenance | 100 % (`data/README.md`) |

## 7. Out of scope
Coloured diamonds, industrial diamond and simulants (except as context); individual-stone appraisal; investment advice.

## 8. Open questions (owned by the committee)
- **OQ1:** should ethical and social provenance be a separate seventh criterion, or stay within C3? (Economics and decision science disagree.) **Resolved in V2 (D79):** stays within C3 (`sec:ddi-design-decisions`).
- **OQ2:** a business criterion C7 (availability, lead time, supplier risk) for the retailer and jeweller profiles? **Resolved in V2 (D80):** no C7; business profiles reinterpret C1/C5/C6, availability is a gate where decisive.
- **OQ3:** where exactly C3 (certification) ends and C4 (environmental evidence) begins, so the same evidence isn't counted twice. **Resolved in V2 (D81):** one channel per evidence item; identity, origin, custody and social conditions in C3, footprint data and its evidence grade in C4.
- **OQ4:** does the 25-page minimum count front matter? Working assumption: arabic-numbered pages only.
