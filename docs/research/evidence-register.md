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
| E-05.1 | Screening by type; UV-transparent / no-N stones referred; DiamondView, FTIR, PL, strain; no rapid tool identifies all lab-grown; some devices pass simulants | `sec:identification`, `sec:properties` | verified | `eatonmagana2016cvd`, `eatonmagana2017hpht`, `eatonmagana2024update` | WP1 web session | 2026-11-28 |
| E-06 | Topic: manufacturing economics | Economics (`ch:economics`) | pending | (none) | (none) | 2026-11-27 |
| E-07 | Topic: market structure and price dynamics | Economics (`ch:economics`) | pending | (none) | (none) | 2026-11-27 |
| E-08 | Topic: consumer preferences and perceived value | Economics / Decision-making | pending | (none) | (none) | 2026-11-27 |
| E-09 | Topic: environmental and ethical considerations | Environmental and ethical assessment (chapter to be confirmed in the PRD) | pending | (none) | (none) | 2026-11-27 |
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
| E-09 | 2026-11-28 web session: WebFetch denied, so 0 sources verified and no verified-claim rows added. The chapter markers are now numbered E-09.1 to E-09.24. V2 correction cycle (RT-03): E-09.25 (a founding NGO observer's withdrawal from the Kimberley Process) and E-09.26 (specific regulator warning letters on environmental claims) were split off as event-specific markers; E-09.18 now covers regulator guidance only. Twelve candidates (existence only) and the rejected sources are in `docs/research/verified/environment.md`. The commissioned footprint studies (Trucost/DPA for the mining side, Sphera statement hosted by Pandora for lab-grown) are COI. |

## Status summary

| Status | Count |
|---|---|
| verified | 7 (E-01.1 to E-05.1, WP1; see `docs/research/verified/technology.md`) |
| pending | 10 |
| assumption | 0 |
| illustrative | 14 |
| open question | 0 |
