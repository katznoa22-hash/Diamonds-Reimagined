# Committee input: Economics, Market Research, Environment and Ethics (V1)

- **Role:** Economics and Market Research expert, also covering environmental and ethical assessment
- **Date:** 2026-11-27
- **Evidence status:** External research access (web search and fetch) was blocked in this session, and `references/references.bib` is empty. Nothing below is a verified finding. No statistic, price, date, title, or URL is given. Institutions are named only as places to look.
- **Files written:** `chapters/03-economics.tex`, `chapters/04-environment-ethics.tex`, this file.

## 1. Recommendations for DDI criteria

### 1.1 Purchase cost
- Define it as the **total acquisition cost** of a specified stone (and optionally setting), not as a category average. Inputs: price, taxes, grading-report cost, and insurance if the user opts in.
- Normalise **within a matched specification** (carat, colour, clarity, cut, and certificate type). Comparing a natural and a laboratory-grown stone of different grades is a different question.
- Use a **lower-is-better** min-max or ratio-to-budget normalisation. Make the user's budget an explicit input, because the main economic trade-off for many buyers is size or quality for the same budget.
- Don't hard-code prices in the model. Read them from a dated data file in `data/` with provenance. Prices for laboratory-grown stones may be moving quickly (hypothesis H2), so a stale price is a defect.

### 1.2 Environmental evidence
- Score the **quality of evidence for the specific stone or supplier**, not the category. This is the hierarchy proposed in `ch:environment`, section `sec:environmental-evidence`: (1) audited stone- or facility-level data with stated LCA boundaries; (2) independently certified supplier-level data; (3) documented self-declaration; (4) peer-reviewed category average as a fallback; (5) unsupported claims, which score zero.
- Optionally add a separate **impact estimate** sub-score, but only from studies with compatible boundaries, functional unit, and electricity assumption. Never mix headline numbers from incompatible studies.
- Put labour and community considerations in a **separate ethics sub-score** using the same evidence hierarchy, so users can weight them independently of carbon (see disagreement D2).

### 1.3 Consumer preferences
- Elicit preferences **from the user**: weights or pairwise comparisons over attributes such as natural origin, size, and brand or signalling value. Don't impose a market-average preference. The economic mechanisms (signalling and authenticity) predict strong heterogeneity (H5).
- Use published survey evidence only to set **default weight ranges** and the bounds of the sensitivity analysis, never as "the" correct weights.
- Keep this criterion **conceptually separate from purchase cost**. Otherwise "I value natural origin" gets double-counted through price.

### 1.4 Economic uncertainty and resale
- Model **expected value loss** over a user-selected holding horizon (purchase cost minus expected resale value), plus a **spread** (scenario range) reflecting uncertainty.
- Give the user a "never resell" option that sets this criterion's weight to near zero. For that buyer, resale is irrelevant.
- If no observable secondary-market data exist for laboratory-grown stones (the open question in `sec:resale`), use **labelled scenarios** (for example continued price decline, stabilisation, or partial recovery) and report rank stability across them. Don't present a point estimate.

## 2. Disagreements with the proposed architecture and DDI list

- **D1: Literature review integrated into thematic chapters. Partial agreement.** Integration fits economics, where evidence is tied to each mechanism. Without a stand-alone review chapter, though, the report risks having **no single place where source quality is assessed**. For economic and environmental claims, sponsorship by an interested party (producers, industry associations, commissioned LCAs) is a central weakness. Recommendation: keep integration, but require (a) a "Critical Review Agenda" section closing each thematic chapter (done in chapters 3 and 4), and (b) a short **cross-cutting source-quality appendix or section** that tabulates each key source by sponsor, method, date, and review status. If the committee rejects (b), record the decision in `docs/decisions.md`.
- **D2: The DDI list has no explicit ethics or social-impact criterion.** "Environmental evidence" alone doesn't cover labour conditions, community effects, or the development dependence of producing countries. Folding these into "environmental" hides a value judgement. Recommendation: either rename the criterion to "environmental and ethical evidence" with two visible sub-scores, or add a seventh criterion. V1 chapter 4 uses the sub-score approach as an interim position.
- **D3: Overlap between "certification and traceability" and "environmental evidence".** Provenance documentation supports both. Define clearly which criterion each piece of evidence feeds, to avoid double-counting (for example: certification = identity and grading assurance; environmental evidence = footprint and practice data).
- **D4: Purchase cost and resale should share one cost model.** They're two ends of the same cash-flow view. Recommend one underlying model (net cost over horizon) exposed as two criteria, so the user can see each separately but the numbers stay consistent.

## 3. Prioritised data needs for V2

Organisations are listed as candidate places to look only. A human must check every source before it enters `references.bib` or `data/`.

| Priority | Data need | Candidate institutions or publication types | Search queries |
|---|---|---|---|
| 1 | Matched-grade wholesale price series, natural vs laboratory-grown (H2) | Industry price-list publishers and trading platforms; industry analysts' annual diamond-industry reports; trade press | `lab-grown diamond wholesale price index`; `lab grown vs natural diamond price ratio 1 carat`; `polished diamond price index history` |
| 2 | Retail price observations and margins (H6) | Online retailers' published price listings; consultancy retail studies; trade press | `lab-grown diamond retail margin`; `lab grown diamond retail price decline jewelers` |
| 3 | Resale and buy-back values (H4) | Pawn and resale market studies; consumer-finance and consumer-advocacy publications; retailer buy-back policies | `lab-grown diamond resale value`; `diamond buyback policy lab grown`; `secondary market natural diamond resale percentage` |
| 4 | Production cost, energy per carat, capacity (H1) | Peer-reviewed materials-science and engineering journals; equipment manufacturers' technical papers; industry analysts | `CVD diamond growth energy consumption per carat`; `HPHT gem diamond production cost`; `lab-grown diamond production capacity by country` |
| 5 | LCA studies with stated boundaries | Peer-reviewed LCA and industrial-ecology journals; ISO-reviewed commissioned studies; producer sustainability reports (as primary data, with caution) | `life cycle assessment mined diamond lab grown`; `carbon footprint per carat diamond mining`; `LCA CVD diamond electricity` |
| 6 | Consumer preference and willingness-to-pay evidence (H5) | Peer-reviewed marketing and consumer-behaviour journals; market-research firms; jewellery trade associations | `consumer perception lab-grown diamonds survey`; `willingness to pay natural vs synthetic diamond`; `signaling engagement ring diamond` |
| 7 | Natural supply concentration and producer behaviour | Kimberley Process statistics; mining companies' annual reports; geological survey mineral-commodity publications | `Kimberley Process rough diamond production statistics`; `diamond mining market share producers`; `mineral commodity summary diamond` |
| 8 | Producing-country dependence on diamond revenue | IMF and World Bank country reports; national statistics offices; extractive-industries transparency reports | `diamond share of exports by producing country`; `diamond revenue government budget producing countries`; `EITI diamond revenue` |
| 9 | Kimberley Process scope and critiques | Kimberley Process official documents; civil-society organisations' reports; academic governance literature | `Kimberley Process critique definition conflict diamonds`; `Kimberley Process reform proposals` |
| 10 | Terminology and environmental-claims guidance | Consumer-protection authorities (for example the US Federal Trade Commission); EU and national regulators; international standards bodies and the international jewellery confederation (ISO, CIBJO) | `FTC guidance laboratory-grown diamond terminology`; `CIBJO diamond terminology synthetic laboratory-grown`; `ISO standard diamond nomenclature` |
| 11 | Laboratory-grown sustainability certifications | Certification bodies' published standards; independent assessments of certification schemes | `lab-grown diamond sustainability certification standard`; `third-party certification lab grown diamond carbon` |

Each dataset added to `data/` needs a sibling `README.md` or `SOURCE.md` with the source, retrieval date, and licence (CLAUDE.md rule 3).

## 4. Ten claims to verify first

These are the claims in chapters 3 and 4 that carry the most argumentative weight. Each currently carries a `\needsource{}` marker.

1. Prices of laboratory-grown diamonds have declined over time, absolutely and relative to matched natural stones (`sec:price-dynamics`, H2).
2. The size and evolution of the laboratory-grown price discount by carat and grade (`sec:price-dynamics`).
3. Natural rough supply is concentrated among a few producers, with significant state participation (`sec:market-structure`).
4. Laboratory-grown capacity is expanding across several countries, with low entry barriers (`sec:market-structure`).
5. Electricity per carat for HPHT and CVD production, and the carbon intensity of grids where production is located (`sec:footprint-dimensions`).
6. Typical resale value of natural diamonds relative to retail price, and whether a secondary market exists for laboratory-grown stones (`sec:resale`).
7. Several producing countries depend heavily on diamond revenues for exports and public income (`sec:labour-development`).
8. The Kimberley Process definition of conflict diamonds and the main published critiques of its scope and enforcement (`sec:certification-traceability`).
9. The current consumer-protection terminology rules for laboratory-grown diamonds in the main markets discussed (`sec:greenwashing`).
10. Survey or experimental evidence on consumer willingness to pay for natural origin and for environmental attributes (`sec:consumer-preferences`).

## 5. Notes for the orchestrator

- `main.tex` already includes `chapters/04-environment-ethics`. The old `chapters/04-decision-making.tex` still exists (awaiting deletion, A17), so two files share the `04-` prefix until a human removes it.
- `chapters/03-economics.tex` references `ch:technology` and `ch:environment`. Both labels exist.
- The hypotheses table uses `p{}` column widths rather than `ll`, so the long text wraps instead of overflowing. No build was run, following instructions.
