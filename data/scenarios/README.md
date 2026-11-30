# DDI scenario inputs: provenance

| File | Status | Source | Created | Used by |
|---|---|---|---|---|
| `ddi_illustrative.json` | **ILLUSTRATIVE** | Chosen by the authors (orchestrator, V2) to demonstrate the DDI method. **Not observed market data and not sourced estimates.** | 2026-11-28 | `scripts/ddi/ddi_model.py`, `scripts/graphs/ddi_*.py` |

## What the values are, and what they aren't
- **Weight profiles** are copied exactly from `chapters/06-ddi.tex`, Table `tab:ddi-profiles`. They were chosen by the authors and are **not** elicited from real people.
- **Raw inputs** (price index, ladder levels, footprint scores, acceptance shares, retention ratios) are **stylized values**. Some *orderings* follow qualitative claims in the draft, and the others are the authors' assumptions (see the table below). All **magnitudes are invented for illustration** and must never be read as estimates.
- **Scenarios S1–S6** are hypothetical stress cases (`sec:ddi-v2-scenarios`). They aren't forecasts, and no probabilities are attached.
- Results computed from this file are statements about **how the method behaves** ("if inputs looked like this, then …"). They are **not findings about diamonds**.

## Where each input ordering comes from
"Follows the claim in …" means the ordering mirrors a qualitative statement in the draft. Those statements are themselves **not verified findings** (where no verified source exists, the chapters state them as labelled assumptions or as the authors' framework; no `\needsource` marker remains), so they don't make the inputs evidence. "Authors' assumption" means nothing in the draft supports the ordering: the authors chose it to build the example.

| Criterion | Input ordering | Basis |
|---|---|---|
| C1 price index | lab-grown (a3, a4, a5: 30) < natural (a1: 100) | Follows the claim in ch. 3, `sec:price-dynamics` (lab-grown sold at a discount at the same grade; still unverified, E-07). |
| C1 price index | a2 (108) > a1 (100): a traceability premium for natural stones | Authors' assumption. |
| C1 price index | a5 (32.4) = a3/a4 (30) × 1.08: the **same relative traceability premium** as a2 over a1 | Authors' assumption, chosen for symmetry. V2 Detector N1: without a premium, a5 weakly dominated a3/a4 by construction. |
| C2 residual quality | all equal (L2) at a fixed specification | Follows the design statement in ch. 6, `sec:ddi-c2` (C2 is expected to discriminate weakly at a fixed specification). This is an expectation of the method, not a sourced claim. |
| C3 certification ladder | a1 = L1 (grading report only) | Follows the definition of a1 in ch. 5, `sec:alt-set` (limited or no verified origin information). |
| C3 certification ladder | a2 = L4 and a5 = L4 | The alternatives are defined to carry enhanced or verified traceability (ch. 5, `sec:alt-set`, for a2). Placing them at the top level L4 rather than L3 is the authors' assumption. |
| C3 certification ladder | a3 = a4 = L2 (declared producer) | Authors' assumption. |
| C4 footprint score | **equal (0.5) for all alternatives** | Follows the claim in ch. 4, `sec:footprint-dimensions` and `sec:environmental-evidence` (category-level climate claims aren't meaningful without boundary, functional unit and electricity assumptions; still unverified). |
| C4 evidence grade | a5 = 3, a2 = 2, a1 = a3 = a4 = 1 | Authors' assumption (a5's grade 3 is part of its definition as the verified lab-grown counterpart of a2). |
| C4 default v° | **0.0 (pessimistic floor)** | Design decision D67 (V2, after INC-20261128-01): with v° at or below every plausible footprint score, non-disclosure can never score better than disclosure, and v4 = (e/3)·ṽ. Changed from 0.3. |
| C5 audience acceptance | natural (0.70, 0.75) > lab-grown (0.50) | Follows the signalling argument in ch. 3, `sec:consumer-preferences` (still unverified, E-08). |
| C5 audience acceptance | a2 > a1 | Authors' assumption. |
| C6 pessimistic retention | natural (0.40, 0.45) > lab-grown (0.05) | Follows the claim in ch. 3, `sec:resale` (still unverified, E-07). |
| C6 pessimistic retention | a2 > a1 | Authors' assumption. |

### Disclosure: what drives a2's results
Wherever a2 (natural, enhanced traceability) leads, **the lead is driven by the input design**. The inputs give a2 the top C3 level, the highest C5 and C6 values, and an evidence grade above every alternative except a5. A high DDI for a2 is therefore a consequence of these choices, not evidence about traceable natural stones. a5 (lab-grown, verified traceability) was added in V2 so that the information hypothesis of `sec:alt-set` is tested on both sides of the market. a5 is identical to a4 except for C3 = L4 and C4 evidence grade 3.

## Scenario rules
- **S1, S2:** the lab-grown overrides apply to all three lab-grown alternatives (a3, a4, a5).
- **S3:** a3 and a4 rise to L3, and the gate tightens to L2 (τ₃ = 0.5). a1 stays at L1, so the stricter gate **excludes a1**. a2 and a5 are already at L4.
- **S4, fixed-budget conversion rule (authors' choice):** every alternative is priced at the budget, C1 = 100 (a1's S0 price). The S0 price difference is moved into C2: an alternative that costs more than a1 in S0 (a2) loses one C2 level (L2 → L1). An alternative that costs much less (a3, a4, a5) rises to the ceiling level L4. The step sizes and the ceiling L4 are the authors' choice and are not derived from price data.
- **S5:** a1 and a2 pessimistic retention falls to 0.20 (the symmetric counterpart of S1 for natural stones).
- **S6:** every alternative's audience acceptance converges to 0.65.

When verified data becomes available (`docs/research/verified/`), a separate `ddi_sourced.json` should be created, with one source key per input. This file stays as the illustrative baseline.
