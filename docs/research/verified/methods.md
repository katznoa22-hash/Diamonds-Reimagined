# Verified Sources: Decision-Science Methodology (V2)

- **Owner:** Decision Science specialist (V2)
- **Session date:** 2026-11-28
- **Protocol:** `docs/research/source-verification-protocol.md` (binding with `CLAUDE.md` rules 1-3)

## Status: 0 verified sources

The session tried to verify sources with **WebFetch**. Permission was **denied** ("Claude Code is running in don't ask mode"), on the first two attempts:

- `https://doi.org/10.1016/0377-2217(90)90057-I`
- `https://doi.org/10.1006/obhd.1995.1048`

Following `CLAUDE.md` (never work around a block) and protocol §4 (a source counts as verified only if its landing page or full text was opened), the session did **not** use any other route: no `curl`, no fetch subagent, and no search snippets. So no source is verified. **No** `references/methods.bib` entries were created, because protocol §4.4 forbids taking metadata from memory or from an AI summary. Every methodology `\needsource{}` marker in chapters 05-08 stays in place.

## Candidate leads (NOT verified, NOT citable)

The leads below come from the assistant's **memory** only. Authors, titles, venues, pages, and DOIs are **unchecked** and may be wrong (protocol §7: AI output is never evidence). They tell a verifier where to start looking. They are not records. Don't copy any of them into a `.bib` file until the source has been opened and checked under protocol §4.

| Marker topic (chapter:line at 2026-11-28) | Candidate lead (unverified) | What to confirm |
|---|---|---|
| Rank reversal from set-dependent normalization (06:88; 08:56) | Belton and Gear, a short note on a shortcoming of Saaty's AHP, *Omega*, 1983. A literature review of rank reversal in MCDM (for example in *Pesquisa Operacional*, around 2018). | That adding or removing an alternative can reverse the ranks of the others, and the role normalization plays in that. |
| Weights are meaningful only relative to value-scale ranges (06:100) | Keeney and Raiffa, *Decisions with Multiple Objectives* (Wiley 1976; Cambridge University Press reissue 1993). Belton and Stewart, *Multiple Criteria Decision Analysis: An Integrated Approach* (Kluwer/Springer, 2002). | That weights in an additive value model are scaling constants tied to the ranges of the value scales. |
| Preferential independence for additive value models (06:118) | Keeney and Raiffa (as above). | The definition of mutual preferential independence as the condition for an additive value function. |
| Swing weighting and range sensitivity (06:144) | von Winterfeldt and Edwards, *Decision Analysis and Behavioral Research* (Cambridge University Press, 1986). Edwards and Barron, "SMARTS and SMARTER", *Organizational Behavior and Human Decision Processes*, 1994. Fischer, "Range sensitivity of attribute weights in multiattribute value models", *OBHDP*, 1995. | The swing-weighting procedure, and the evidence that elicited weights are, or should be, sensitive to attribute ranges. |
| AHP, consistency ratio, rank-reversal critiques (06:145; 07:30) | Saaty, "How to make a decision: the analytic hierarchy process", *European Journal of Operational Research*, 1990. Belton and Gear (1983). | The consistency ratio, the conventional threshold of about 0.10, and the documented rank-reversal critique. |
| SMAA and rank acceptability indices (06:240) | Lahdelma, Hokkanen, and Salminen, "SMAA: stochastic multiobjective acceptability analysis", *EJOR*, 1998. Tervonen and Figueira, a survey of SMAA methods, *Journal of Multi-Criteria Decision Analysis*, 2008. | The definition of the rank acceptability index as the share of the weight space giving an alternative rank r. |
| Validating MCDA models without a ground-truth ranking (07:7) | Belton and Stewart (2002), on "requisite" models and validation. | That MCDA models are validated by process, face validity, and sensitivity rather than against a true ranking. |
| Weight-elicitation biases (no marker yet) | Weber and Borcherding, "Behavioral influences on weight judgments in multiattribute decision making", *EJOR*, 1993. | Documented biases such as range insensitivity and the splitting effect. |

## Per-source records

### `aires2018rankreversal` (verified 2026-11-29, V3)
- **Citation:** R. F. de F. Aires, L. Ferreira, "The Rank Reversal Problem in Multi-Criteria Decision Making: A Literature Review," *Pesquisa Operacional* 38(2):331–362, 2018, DOI 10.1590/0101-7438.2018.038.02.0331 (metadata: Crossref; open access on SciELO).
- **Claims confirmed (SciELO HTML, ~39 % read verbatim by the web-fetch agent):** "RR refers to a change in the ordering among alternatives previously defined, after the addition or removal of an alternative" (§1); normalization is "the fundamental mathematical reason for the occurrence of rank reversal in the relative measurement mode" (§4.1; AHP-specific).
- **Tier:** 1–2 (peer-reviewed review). **COI:** none known.

### `dclg2009mca` (verified 2026-11-29, V3, prompt 15)
- **Citation:** Department for Communities and Local Government, *Multi-Criteria Analysis: A Manual*, London, Jan. 2009, ISBN 978-1-4098-1023-0; official PDF on GOV.UK, read in full text (pdftotext) by the orchestrator. The PDF names no individual authors.
- **Quotes:** "this simple arithmetic is only appropriate if the criteria are mutually preference independent" (p. 26); "This condition has to be met if the sum of weighted averages is to be used to combine preference scores across criteria" (p. 37); "Most proponents of MCDA now use the method of 'swing weighting' to elicit weights for the criteria" (p. 64); glossary: swing-weighting judgements "take account of the range of real-world difference in the options on the criteria" (p. 154); "A requisite model is one that is just good enough to resolve the issues at hand" (p. 71); "sufficient in form and content to resolve the issues at hand" (p. 111).
- **Tier:** 4 (government guidance). No consistency-ratio threshold is given in the manual.

### `lahdelma2001smaa2` (verified 2026-11-29, abstract level)
- **Citation:** R. Lahdelma, P. Salminen, "SMAA-2: Stochastic Multicriteria Acceptability Analysis for Group Decision Making," *Operations Research* 49(3):444–454, 2001, DOI 10.1287/opre.49.3.444.11220 (Crossref metadata and abstract).
- **Supported (abstract):** SMAA explores the weight space to describe the valuations that make each alternative preferred; SMAA-2 considers all ranks, not only the first. Quote: "the more holistic SMAA-2 analysis can be used to identify good compromise candidates".

### `saaty1994decide` (verified 2026-11-29, abstract level)
- **Citation:** T. L. Saaty, "How to Make a Decision: The Analytic Hierarchy Process," *Interfaces* 24(6):19–43, 1994, DOI 10.1287/inte.24.6.19 (Crossref).
- **Quote (abstract):** "Comparisons must fall in an admissible range of consistency."

### Checked 2026-11-29, NOT verified (metadata only, from Crossref)
Saaty 1990 (EJOR 48(1):9–26, DOI 10.1016/0377-2217(90)90057-I); Belton & Gear 1983 (Omega 11(3):228–230, DOI 10.1016/0305-0483(83)90047-6); Lahdelma, Hokkanen & Salminen 1998 (EJOR 106(1):137–143, DOI 10.1016/S0377-2217(97)00163-X); Edwards & Barron 1994 (OBHDP 60(3):306–325, DOI 10.1006/obhd.1994.1087); Fischer 1995 (OBHDP 62(3):252–266, DOI 10.1006/obhd.1995.1048); Keeney & Raiffa (CUP 1993, DOI 10.1017/CBO9781139174084); Belton & Stewart (Springer 2002, DOI 10.1007/978-1-4615-1495-4). Publisher pages returned redirect stubs or login walls, so no claim could be confirmed; a human with library access can verify them (A26).

Add one block per source here only after it has been verified, using the fields from protocol §4: key, full citation, DOI/URL, access date, claim confirmed, location (page, section, or equation), verbatim quote of at most 25 words, tier, COI, verified by, and agent-run record.

## Rejected sources

None were assessed, because no source could be opened.
