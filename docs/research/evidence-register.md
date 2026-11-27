# Evidence Register

- **Maintained under:** `docs/research/source-verification-protocol.md`
- **Created:** 2026-11-27 (V1), in a session with **no external research access**
- **Current state:** 0 verified sources. Every row below is a research **topic** awaiting evidence, not a claim that has been checked.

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
| E-06 | Topic: manufacturing economics | Economics (`ch:economics`) | pending | (none) | (none) | 2026-11-27 |
| E-07 | Topic: market structure and price dynamics | Economics (`ch:economics`) | pending | (none) | (none) | 2026-11-27 |
| E-08 | Topic: consumer preferences and perceived value | Economics / Decision-making | pending | (none) | (none) | 2026-11-27 |
| E-09 | Topic: environmental and ethical considerations | Environmental and ethical assessment (chapter to be confirmed in the PRD) | pending | (none) | (none) | 2026-11-27 |
| E-10 | Topic: strategic implications for consumers and businesses | Decision-making (`ch:decision-making`) / Conclusion | pending | (none) | (none) | 2026-11-27 |

Chapter assignments follow the current files in `chapters/`. Update them when the full PRD fixes the final report architecture.

## Notes

| ID | Notes (excerpt location, unit/year/geography/method, COI, disagreements) |
|---|---|
| (none yet) | |

## Status summary

| Status | Count |
|---|---|
| verified | 0 |
| pending | 10 |
| assumption | 0 |
| illustrative | 0 |
| open question | 0 |
