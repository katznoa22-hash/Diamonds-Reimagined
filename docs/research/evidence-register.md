# Evidence Register

- **Maintained under:** `docs/research/source-verification-protocol.md`
- **Created:** 2026-11-27 (V1), in a session with **no external research access**
- **Current state:** 0 verified sources. The E-rows below are research **topics** awaiting evidence, not claims that have been checked. The ILL-rows record illustrative DDI inputs (RT-04) and are not evidence.

## How to use this register

- Each substantive claim or quantitative figure in the report gets **one row**. The topic rows below (E-01 to E-10) are parents. When drafting produces specific claims, add child rows numbered `E-01.1`, `E-01.2`, and so on.
- Start the matching `\needsource{}` argument with the row ID, for example `\needsource{E-03.2: …}`.
- **Evidence status** must be one of:
  - `verified`: a source was opened and the claim was confirmed at a recorded page or section (protocol §4)
  - `pending`: a source is still needed
  - `assumption`: the report states it as an explicit assumption, labelled as such in the text
  - `illustrative`: a made-up scenario value used only for demonstration, labelled as such in the text
  - `open question`: the evidence is missing or conflicting, and the report says so
- **Verified by:** the name of the person who checked it, or `web session YYYY-MM-DD` with a link to its `docs/agent-runs/` record. Never fill this in for a check that didn't happen.
- **Date:** the date the status was last changed (ISO `YYYY-MM-DD`).
- **Quantitative rows** must also record the unit, reference year, geography or segment, and method in the notes (protocol §6.1).
- **COI:** write `COI` in the notes for any industry-funded or trade-association source (protocol §3.5).

## Register

| ID | Claim | Chapter / section | Evidence status | Source key | Verified by | Date |
|---|---|---|---|---|---|---|
| E-01 | Topic: natural diamond formation and extraction | Technology (`ch:technology`) | pending | (none) | (none) | 2026-11-27 |
| E-02 | Topic: laboratory-grown diamond production | Technology (`ch:technology`) | pending | (none) | (none) | 2026-11-27 |
| E-03 | Topic: HPHT and CVD growth technologies | Technology (`ch:technology`) | pending | (none) | (none) | 2026-11-27 |
| E-04 | Topic: physical, chemical, and optical properties | Technology (`ch:technology`) | pending | (none) | (none) | 2026-11-27 |
| E-05 | Topic: grading and certification | Technology / Decision-making | pending | (none) | (none) | 2026-11-27 |
| E-01.1 | Natural diamond stability >4 GPa, 950–1400 °C; ages billions of years older than host kimberlite/lamproite; three rare carrier magmas | `sec:natural-formation` | verified | `shirey2013geology` | WP1 web session (tool-logged) | 2026-11-28 |
| E-02.1 | HPHT and CVD dominate; CVD now dominates GIA lab-grown submissions, majority HPHT-treated (attributed to GIA, COI) | `sec:synthesis`, `sec:post-growth` | verified | `eatonmagana2024update` | WP1 web session | 2026-11-28 |
| E-03.1 | HPHT: capsule, carbon source, Fe/Ni/Co flux, temperature gradient, cuboctahedral habit, metallic inclusions and magnetism, N getters, boron → blue | `sec:hpht` | verified | `eatonmagana2017hpht`, `eatonmagana2024update` | WP1 web session | 2026-11-28 |
| E-03.2 | CVD: methane + hydrogen, microwave plasma, <1 atm, seed plates, layer-by-layer growth, striations, typically type IIa, HPHT-treated to remove brown | `sec:cvd`, `sec:post-growth` | verified | `eatonmagana2016cvd`, `eatonmagana2017hpht`, `eatonmagana2024update` | WP1 web session | 2026-11-28 |
| E-04.1 | Type classification (N presence/arrangement, boron); determined by FTIR; >95 % natural type Ia; colourless lab-grown all type II | `sec:diamond-types` | verified | `breeding2009type`, `eatonmagana2024update` | WP1 web session + PDF read | 2026-11-28 |
| E-04.2 | Colourless lab-grown share many gemmological and physical properties; CVD clarity comparable | `sec:properties` | verified | `eatonmagana2024update`, `eatonmagana2016cvd` | WP1 web session | 2026-11-28 |
| E-04.3 | Diamond composed solely of carbon, tetrahedral network; metastable (graphite stable at room T and P); hardest, highest thermal conductivity, wide transparency; atomic H etches graphite preferentially in CVD | `sec:what-diamond-is`, `sec:cvd` | verified | `may2000thinfilms` | V3 orchestrator (author's PDF pp. 473–476) | 2026-11-29 |
| M-01 | Rank reversal after adding/removing an alternative is a documented MCDM problem | `sec:ddi-weighted-sum`, ch. 8 | verified | `aires2018rankreversal` | V3 web session (SciELO) | 2026-11-29 |
| M-02 | Mutual preference independence required for the weighted sum; swing weighting standard and range-dependent; requisite models | `sec:ddi-weighted-sum`, `sec:ddi-elicitation`, `ch:validation` | verified | `dclg2009mca` | V3 orchestrator (GOV.UK PDF) | 2026-11-29 |
| M-03 | SMAA explores the weight space; SMAA-2 considers all ranks | `sec:ddi-v2-sensitivity` | verified (abstract) | `lahdelma2001smaa2` | V3 web session (Crossref) | 2026-11-29 |
| M-04 | AHP comparisons must fall in an admissible range of consistency | `sec:val-face` | verified (abstract) | `saaty1994decide` | V3 web session (Crossref) | 2026-11-29 |
| E-01.2 | Recovery ranges from large-scale (crushing, scrubbing, separation) to artisanal digging; ~13 Mt ore per t diamond (literature value); energy, tailings, artisanal share ~1/5, 1.3 life days per carat (DALY) | `sec:natural-formation`, `sec:footprint-dimensions`, `sec:labour-development` | verified | `furberg2020natural` | V3 orchestrator (Chalmers PDF) | 2026-11-29 |
| E-02.2 | CVD makes very large SCD gemstones; MWCVD for largest stones; HPHT for mass production in China | `sec:synthesis` | verified | `may2025newhope` | V3 web session (PMC) | 2026-11-29 |
| E-04.4 | Simulants are not diamonds; lab-grown same crystal structure, nearly the same properties | `sec:synthesis` | verified (GIA, COI) | `gia2026simulants` | V3 web session | 2026-11-29 |
| E-04.5 | Type reflects history; B aggregates from A centres; HPHT treatment and irradiation of natural diamonds; SiV identification of CVD | `sec:diamond-types`, `sec:post-growth`, `sec:cvd` | verified | `breeding2009type`, `eatonmagana2016cvd` | V3 orchestrator (PDFs) | 2026-11-29 |
| E-05.2 | 4Cs definition | `sec:grading` | verified (GIA, COI) | `gia2026fourcs` | V3 web session | 2026-11-29 |
| E-08.3 | UK poll (n=2,079, Apr 2025) reports more interest among younger adults (qualitative use only; figures not used, EV6) | `sec:consumer-preferences` | verified (Tier 5 poll, illustration only) | `yougov2025labgrown` | V3 web session | 2026-11-29 |
| E-06.1 | Growing capacity in small units (press 1,200–2,400 ct/yr; reactor $200k–600k); mine example $500M for 51 % of 4.5 Mct/yr; up-front capex per annualised carat lower for mining ($217) than HPHT ($500–833) and CVD ($549–1,648) | `sec:value-chain` | verified | `zhdanov2024capex` | V4 web session (PMC) | 2026-11-29 |
| E-07.5 | De Beers 75–80 % of world rough sales for most of the 20th century; ~40 % by value, 29 % by volume in 2012 | `sec:value-chain` | verified | `shor2014auctions` | V4 web session | 2026-11-29 |
| E-07.6 | Main lab-grown suppliers Chinese and Indian; <1 Mct (~2015) to an expected 25 Mct for jewellery (2025); wholesale prices −90 % since 2019; retail gross margins ~80 % (IMF citing analyst Zimnisky) | `sec:value-chain`, `sec:price-dynamics` | verified (Tier 4 relaying Tier 5; attributed) | `imf2025botswana` | V4 orchestrator (IMF PDF) | 2026-11-29 |
| E-03.3 | Non-GIA confirmation: brown as-grown CVD, HPHT treatment, lamellar vs ring-like growth, 737 nm not conclusive (8 + 8 samples; producer co-author) | `sec:cvd` | verified | `lu2021cvd` | V4 web session (PMC) | 2026-11-29 |
| E-05.3 | Assure Program: third-party tests; zero false-positive rate in 14 of 32 instruments (2019) and 15 of 18 in another round (no year in the recorded quote; corrected 2026-11-30, prompt 21) | `sec:identification` | verified (COI: natural side) | `gia2025converge` | V4 web session | 2026-11-29 |
| A1-A8 | Economic working assumptions (tab:economic-assumptions) | `ch:economics` | assumption | (none) | V3 (D90) | 2026-11-29 |
| E-05.1 | Screening by type; UV-transparent / no-N stones referred; DiamondView, FTIR, PL, strain; no rapid tool identifies all lab-grown; some devices pass simulants | `sec:identification`, `sec:properties` | verified | `eatonmagana2016cvd`, `eatonmagana2017hpht`, `eatonmagana2024update` | WP1 web session | 2026-11-28 |
| E-06 | Topic: manufacturing economics | Economics (`ch:economics`) | pending | (none) | (none) | 2026-11-27 |
| E-07 | Topic: market structure and price dynamics | Economics (`ch:economics`) | pending | (none) | (none) | 2026-11-27 |
| E-07.1 | Natural rough production 2024: 107.9 M ct world total; Russia ≈35 %, Russia + Botswana + Angola + Canada ≈77 % of volume | `sec:value-chain` | verified | `eco-kp2024summary` | WP2 web session (tool-logged; PDF table read) | 2026-11-29 |
| E-07.4 | India recorded ≈114.3 M ct rough imports in 2024, ≈40 % of 288.7 M ct recorded KP imports | `sec:value-chain` | verified | `eco-kp2024summary` | WP2 web session (PDF table read) | 2026-11-29 |
| E-08 | Topic: consumer preferences and perceived value | Economics / Decision-making | pending | (none) | (none) | 2026-11-27 |
| E-08.1 | Ethical positioning of luxury lab-grown products is more effective for low-materialism consumers (only what the recorded abstract quote states; "three experiments" and "may backfire" removed 2026-11-30, prompt 21) | `sec:consumer-preferences` | verified (abstract) | `eco-keech2020materialism` | WP2 web session (publisher abstract) | 2026-11-29 |
| E-09.17 | US FTC Guides: diamond defined without origin; "cultured" allowed only with disclosure (e.g. "laboratory-grown") that the stone is not mined; "natural" removed from definition in 2018 | `ch:environment` (disclosure) ; `sec:consumer-preferences` | verified | `eco-ftc16cfr2312`, `eco-ftc2018guides` | WP2 web session (eCFR API + Federal Register) | 2026-11-29 |
| E-09 | Topic: environmental and ethical considerations | Environmental and ethical assessment (chapter to be confirmed in the PRD) | pending | (none) | (none) | 2026-11-27 |
| E-09.9a | MW-CVD diamond *film* (not gem): electricity and substrate dominate impacts; wind/solar instead of global average electricity cuts GWP 62–71 %, raises mineral resource scarcity 57–73 % | `ch:environment` (lab-growth footprint) | verified (full text, p. 365) | `env-furberg2024lca` | WP2 web session (open-access PDF read) | 2026-11-29 |
| E-09.11 | KP: certification scheme for rough diamonds to exclude conflict diamonds; definition of conflict diamonds; certificate per shipment | `ch:environment` (KP) | verified (full text, pp. 1–3) | `env-kpcs2002core` | WP2 web session (PDF read) | 2026-11-29 |
| E-09.13 | KP definitions apply to rough diamonds; "DIAMOND means a natural mineral" | `ch:environment` (KP) | verified (full text, p. 3) | `env-kpcs2002core` | WP2 web session (PDF read) | 2026-11-29 |
| E-09.18a | Green Guides: marketers should not make unqualified general environmental benefit claims | `ch:environment` (disclosure) | verified (regulation text) | `env-ftc16cfr2604` | WP2 web session (eCFR API) | 2026-11-29 |
| E-09.21a | IMF: Botswana growth to slow to 1 % in 2024 "primarily because of a diamond market contraction"; cheaper lab-grown diamonds listed as a risk | `ch:environment` (producing countries) | verified (press release text) | `env-imf2024botswana` | WP2 web session | 2026-11-29 |
| E-09.25 | Global Witness left the KP (2 Dec 2011); observer since 2003; reasons | `ch:environment` (KP) | verified (press release text) | `env-globalwitness2011kp` | WP2 web session | 2026-11-29 |
| E-09.26 | FTC staff sent warning letters (Apr 2019; the count is not in the recorded quote, corrected 2026-11-30, prompt 21) to marketers of simulated/lab-created diamond jewellery; several noted "eco-friendly", "eco-conscious", "sustainable" claims | `ch:environment` (disclosure) | verified (press release text; letters themselves not read) | `env-ftc2019letters` | WP2 web session | 2026-11-29 |
| E-10 | Topic: strategic implications for consumers and businesses | Decision-making (`ch:decision-making`) / Conclusion | pending | (none) | (none) | 2026-11-27 |

### Illustrative DDI inputs (RT-04)

These rows are **not evidence**. They record that every DDI input in V2 is an illustrative value chosen by the authors. Source of every row: `data/scenarios/ddi_illustrative.json`, with the basis of each input ordering in `data/scenarios/README.md`. Used in `chapters/06-ddi.tex` (`sec:ddi-illustrative`).

| ID | Claim | Chapter / section | Evidence status | Source key | Verified by | Date |
|---|---|---|---|---|---|---|
| ILL-C1 | C1 purchase cost: price index per alternative (`baseline_inputs.*.C1`) | DDI (`sec:ddi-illustrative`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-C2 | C2 physical quality: residual quality level per alternative | DDI (`sec:ddi-illustrative`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-C3 | C3 certification ladder level per alternative | DDI (`sec:ddi-illustrative`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-C4 | C4 footprint score, evidence grade, and default v° | DDI (`sec:ddi-c4`, `sec:ddi-illustrative`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-C5 | C5 audience acceptance share per alternative | DDI (`sec:ddi-illustrative`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-C6 | C6 pessimistic retention ratio per alternative | DDI (`sec:ddi-illustrative`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-AG | Normalization anchors (C1–C6) and the C3 gate | DDI (`sec:ddi-normalization`, `sec:ddi-gates`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-W | Weight profiles (six profiles, `tab:ddi-profiles`) | DDI (`sec:ddi-profiles`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-S1 | Scenario S1: continued lab-grown price decline | DDI (`sec:ddi-v2-scenarios`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-S2 | Scenario S2: lab-grown price stabilization | DDI (`sec:ddi-v2-scenarios`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-S3 | Scenario S3: traceability becomes the norm, gate L2 | DDI (`sec:ddi-v2-scenarios`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-S4 | Scenario S4: fixed-budget framing and its conversion rule | DDI (`sec:ddi-v2-scenarios`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-S5 | Scenario S5: natural resale weakens | DDI (`sec:ddi-v2-scenarios`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |
| ILL-S6 | Scenario S6: audience acceptance converges | DDI (`sec:ddi-v2-scenarios`) | illustrative | `ddi_illustrative.json`; README | (not applicable) | 2026-11-28 |

Chapter assignments follow the current files in `chapters/`. Update them when the full PRD fixes the final report architecture.

## Notes

| ID | Notes (excerpt location, unit/year/geography/method, COI, disagreements) |
|---|---|
| (none yet) | |
| E-07.1, E-07.4 | KP *Annual Global Summary 2024*, single-page table, report dated 10/14/2026. Unit: carats; year 2024; natural rough as reported by KP participants; country-level only (not firm-level, so E-07.3 on producing firms stays pending). Shares computed by the authors from the printed volumes: Russia 37,322,793.87 / 107,903,013.87; top four 82,800,066 / 107,903,013.87; India imports 114,308,772.21 / 288,691,882.65. Imports include re-imports through trading hubs, so the India share indicates, but does not measure, cutting concentration. |
| E-09.9a | Scope caveat: diamond film for coatings/semiconductors (functional unit 1 cm² film), not gem production; used only as indirect evidence, so E-09.9 and E-09.24 stay pending. Open access CC-BY 4.0, read via the Chalmers repository copy of the version of record. |
| E-09.11, E-09.13 | WTO-hosted copy of the KPCS core document; adoption date not printed on pp. 1–3 (year from file name, `% TODO(source)` in the bib). |
| E-09.21a | IMF press release gives mineral revenue (not diamond-specific) as % of GDP: 13.3 (2022), 7.4 (2023), 5.8 (2024 proj.). Diamond share of exports/revenue not shown, so E-09.21 stays pending. |
| E-09.25 | NGO primary statement of its own position (Tier 6 for the event). The source says "official Observer since 2003", not "founding member". |
| E-08.1 | Only the publisher abstract was read (full text paywalled). Study design not recorded verbatim; product category is "luxury lab-grown (synthetic) products", not diamonds only. |
| E-09.17 | eCFR fetched via the renderer API (the HTML page redirected to a captcha host). The "up to date as of" date was not shown in the fetched content. FR 83(159): 40665–40675, 16 Aug. 2018: "Based on changes in the market" (Diamond Definition section). |
| E-09 | 2026-11-28 web session: WebFetch denied, so 0 sources verified and no verified-claim rows added. The chapter markers are now numbered E-09.1 to E-09.24. V2 correction cycle (RT-03): E-09.25 (a founding NGO observer's withdrawal from the Kimberley Process) and E-09.26 (specific regulator warning letters on environmental claims) were split off as event-specific markers; E-09.18 now covers regulator guidance only. Twelve candidates (existence only) and the rejected sources are in `docs/research/verified/environment.md`. The commissioned footprint studies (Trucost/DPA for the mining side, Sphera statement hosted by Pandora for lab-grown) are COI. |

## Status summary

| Status | Count |
|---|---|
| verified | V2: 18 rows from 15 sources; V3: E-04.3, M-01 to M-04, E-01.2, E-02.2, E-04.4, E-04.5, E-05.2, E-08.3 (10 sources added). 25 distinct cited sources in total; abstract-level only for `eco-keech2020materialism`, `lahdelma2001smaa2`, `saaty1994decide`; see `docs/research/verified/*.md` V4: E-06.1, E-07.5, E-07.6, E-03.3, E-05.3 (5 sources added; 30 distinct cited sources) |
| pending | 10 topic parents (no `\needsource` marker remains in the chapters, V3) |
| assumption | 8 (A1-A8) |
| illustrative | 14 |
| open question | 0 |
