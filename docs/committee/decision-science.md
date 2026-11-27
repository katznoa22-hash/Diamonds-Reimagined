# V1 Expert Committee: Decision Science

Role: Decision Science expert. Scope: the decision framing and the Diamond Decision Index (DDI), the report's original contribution.

Files written in this pass:
- `chapters/05-alternatives.tex` (Decision Context and Alternatives, `ch:alternatives`)
- `chapters/06-ddi.tex` (The Diamond Decision Index, `ch:ddi`)
- `chapters/07-validation.tex` (Implementation and Validation Methodology, `ch:validation`)
- this file

Evidence status: `references/references.bib` is empty and external research was not available. The chapters contain no `\cite{}`, no statistics and no empirical weights. Every claim that needs the literature (methodology or market facts) carries a `\needsource{...}` marker that says what a source has to establish. The weight profiles in `tab:ddi-profiles` were chosen by the author to show contrasting priorities. They are labelled illustrative in the caption, the column header, the body text and an Assumption box.

## 1. Design rationale

1. **Separate facts from values.** The framing (`sec:alt-structure`) treats a decision as (decision-maker, alternatives, criteria, weights, scenario). Evidence can inform the alternatives, criteria and scenarios. The weights belong to the stakeholder. So the report never says which diamond is "better". It says which alternative fits a stated profile, under a stated scenario, and how robust that result is.
2. **Fixed-specification unit of comparison.** Stones are compared at the same nominal grade specification. Without a fixed unit, a price difference could show up both as cost and as quality. The fixed-budget framing is kept as scenario S4 instead of being mixed into the baseline.
3. **Transparency over sophistication.** The baseline is a weighted sum that can be checked by hand. Sophistication goes into the *robustness reporting* (intervals, break-even weights, rank acceptability), not into the aggregation rule.
4. **Hybrid aggregation.** Hard requirements are modelled as gates (screening) applied before compensatory aggregation. Excluded alternatives are labelled with the gate that excluded them and are not given a score of zero.
5. **Normalization consistent with weighting.** Target-based anchors (L_k, U_k) are the same ranges used for swing weighting, so the weights keep a meaning. This also removes the set-dependent rank reversal of min–max normalization.
6. **Robustness is part of the result.** Every ranking is reported together with its robustness statement (`sec:ddi-v2-reporting`). The closed-form break-even weight (`eq:ddi-breakeven`) gives a robustness number that is easy to interpret and that a test can check.

## 2. Disagreements with the given criterion list, and resolutions

| # | Issue | Disagreement | Resolution in the draft |
|---|---|---|---|
| D1 | "Consumer preferences" (C5) | As written, this is a property of the *decision-maker*, not of the alternative. Scoring it as a criterion and also using it to set weights counts the decision-maker's taste twice. | C5 is redefined as **acceptance by the audience that matters** (recipient, or the retailer's customer base): an external, survey-measurable property. The decision-maker's own priorities enter only through the weights. (`sec:ddi-c5`) |
| D2 | Cost (C1) vs. economic uncertainty and resale (C6) | Both concern money. A falling lab-grown price would make the stone cheaper now and riskier to hold. If both criteria absorbed the same price trend, the effect would be counted twice. | Three rules: C1 is point-in-time only; C6 is the dimensionless ratio rho⁻ = R⁻/P, so the price level cancels; each scenario channel is assigned to exactly one criterion. For the investment profile, V2 also tests a coupled net-cost variant P(1 − rho). (`sec:ddi-double-counting`) |
| D3 | C6 bundles two things | "Uncertainty" and "resale" are different quantities (dispersion vs. level), which suggests sub-weights. | Scored as **pessimistic retention** rho⁻ (the lower end of the plausible range), which combines level and uncertainty in one number without a seventh criterion. Liquidity remains an indicator. |
| D4 | Physical quality (C2) at a fixed specification | If the headline grades are held fixed, C2 barely varies across alternatives. Under min–max normalization, tiny differences would be stretched to the full [0,1] range. | C2 is defined as **residual** quality (position within the band, cut and finish, treatment disclosure). Target-based anchors prevent the stretching. Low discrimination is reported as an intended property. C2 becomes the main channel in the fixed-budget scenario S4. |
| D5 | "Environmental evidence" (C4) is ambiguous | It could mean environmental *impact* or *quality of evidence*. Scoring only impact rewards unverified claims, and scoring only evidence ignores performance. | C4 = performance as evidenced: the footprint score is shrunk toward a conservative default in proportion to the weakness of the evidence (`eq:ddi-c4`). The default value is a stated stakeholder judgment. |
| D6 | Missing criterion: ethical and social provenance | Labour and community issues are not covered by any of the six criteria. | Folded into C3 as part of origin documentation, on the grounds that an ethical claim is only as credible as the chain of custody behind it. Flagged for committee review: the ethics expert may argue for a separate criterion. |
| D7 | Missing business criteria: availability, lead time, supplier and reputational risk | Relevant for the retailer and jeweller archetypes, but absent from the list. | Not added in V1, to keep one common criterion set across stakeholder classes. C6 is reinterpreted as inventory value risk for businesses. Recorded as a candidate optional C7 for V2 if the committee's face-validity review asks for it. |
| D8 | Measurability of C5 and C6 | Both depend on survey and secondary-market data that may not exist for each alternative separately (for example HPHT vs. CVD). | Interval inputs are allowed. Missing inputs stay marked as missing and are never estimated. Overlapping DDI intervals are reported as "not separable". |

## 3. Disagreements with the proposed architecture, and resolutions

| # | Issue | Disagreement | Resolution |
|---|---|---|---|
| A1 | Pure weighted sum | A purely compensatory sum lets a very low price offset a missing grading report, which most stakeholders would reject. | Gates before aggregation (`eq:ddi-gate`). The typical gate is C3 at level L1. Gates and weights are kept conceptually separate (Key point box). |
| A2 | Weighted sum's independence assumption | Additive models need approximate preferential independence, and cost and resale may interact for investors. | Narrow criterion definitions make independence plausible. The net-cost variant is tested in V2 to see whether the interaction changes the ranking. Source marker added. |
| A3 | HPHT and CVD as separate alternatives | Buyers may not distinguish them and may not be offered the choice. Splitting them could suggest a difference that the evidence does not support. | Kept separate as briefed, because a tie is itself a finding. Merging them is explicitly allowed if they are practically tied for all profiles. |
| A4 | "Natural with enhanced traceability" | This is not a different stone but a different information package, so it is arguably a level of C3 rather than an alternative. | Kept as alternative a2 *because* it isolates the value of information: the gap between a1 and a2 measures how much of the natural vs. lab-grown comparison concerns documentation rather than the stone. |
| A5 | Business decisions as single-choice | A retailer chooses an assortment *mix*, which is a portfolio problem, not a pick-one choice. | Stated as an Assumption: the DDI supplies per-category scores. Optimizing the mix is out of scope for V1. |
| A6 | Probabilistic scenarios | Assigning probabilities to market scenarios would add apparent precision with no defensible basis. | Scenarios are reported separately, without probabilities. "Scenario-robust" means ranking first in every scenario. |
| A7 | Choice of weighting method | Direct rating ignores ranges, and pairwise comparison (AHP) is costly and has its own rank-reversal critiques. | Swing weighting is primary (consistent with the anchors). Direct rating is a check in the user study, and pairwise comparison is reserved for the committee, where its consistency check is useful. |

## 4. Open items for other committee members

- **Ethics or environment expert:** confirm or reject folding ethical provenance into C3 (D6), and propose the default score v4° for C4.
- **Economics expert:** confirm the C1 and C6 separation rules (D2) and provide sourced magnitudes for scenarios S1–S3.
- **Technology expert:** advise whether any criterion plausibly separates HPHT from CVD (A3), and how post-growth treatment disclosure should enter C2.
- **All:** the `\needsource` markers in chapters 05–07 list the methodological sources needed (rank reversal, preferential independence, swing weighting, AHP consistency, SMAA, validation without ground truth). Each needs a human-verified reference before V4.

## 5. Notes for integration

- Cross-references used: `ch:technology`, `ch:economics`, `ch:alternatives`, `ch:ddi`, `ch:validation`, plus section, table and equation labels defined in these three chapters. No references to labels in chapters 04 or 08 were used, because those files were being written in parallel.
- The math avoids amsmath-only commands (`\eqref`, `\text`, `\boldsymbol`, `\lvert`), because the class does not load amsmath explicitly.
- Enumerations use `enumitem` keys (`label=`, `start=`, `style=nextline`), which the class loads.
- No build was run in this pass, as instructed. The detector should check the long `ivorytable` with `p{}` columns (`tab:ddi-criteria`) for overfull boxes, and check `eq:ddi-norm` for line width.
