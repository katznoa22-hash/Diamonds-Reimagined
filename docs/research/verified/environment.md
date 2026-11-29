# Environment and Ethics (E-09): Source Verification Record

- **Session:** V2 environment research, web session 2026-11-28 (Environmental and Ethical Assessment specialist)
- **Access date:** 2026-11-28
- **Tools:** WebSearch **available**. WebFetch **denied** (the permission mode rejected the first call, an eCFR request for 16 CFR Part 23). Following `CLAUDE.md`, the block was not worked around: no curl, no proxy agent, no rephrased fetch.
- **Result:** **0 verified sources.** Under `source-verification-protocol.md` §4 and §7, a search-result snippet, or the search tool's own summary of it, only shows that a candidate source probably exists. It is not a check of the claim. Nothing below has `verified` status, no quote is recorded as verbatim, and no entry was added to `references/environment.bib`.
- **Update 2026-11-29 (prompt 11): 6 verified sources**, see the next section. The 2026-11-28 result above is kept as history.
- **Footprint CSV:** not created. No figure was verified, and the candidate figures (see C1–C3) come from commissioned studies with different functional units, boundaries and electricity assumptions, so they aren't comparable as reported.

## Verified 2026-11-29 (WP2 session, prompt 11)

Fetched via the `web-fetch` agent (per-fetch approval, D72). Where the agent could not extract PDF text, the saved PDF was read page by page in the main session. **Level** distinguishes full-text reading from abstract-only reading.

| Key | Candidate | Level | Verbatim excerpt (≤25 words) and location | Supports |
|---|---|---|---|---|
| `env-kpcs2002core` | C8 | Full text, pp. 1–3 | "CONFLICT DIAMONDS means rough diamonds used by rebel movements or their allies to finance conflict aimed at undermining legitimate governments" (Sec. I); "DIAMOND means a natural mineral" (Sec. I) | E-09.11, E-09.13 |
| `env-globalwitness2011kp` | C9 | Full press release | "Global Witness today announced that it has left the Kimberley Process"; "official Observer in the Kimberley Process since 2003" | E-09.25 |
| `env-ftc2019letters` | C7 | Full press release (the letters PDF was **not** read) | "Several letters also note that the companies have advertised their jewelry as "eco-friendly," "eco-conscious," or "sustainable,"" | E-09.26 |
| `env-ftc16cfr2604` | new | Full section text (eCFR API) | "marketers should not make unqualified general environmental benefit claims" (§ 260.4(b)) | E-09.18 (partial) |
| `env-imf2024botswana` | C10 | Full press release | "Growth is expected to slow further to 1 percent in 2024 primarily because of a diamond market contraction." | E-09.21 (partial) |
| `env-furberg2024lca` | C4 | Full text (open-access version of record via Chalmers), p. 365 abstract read in the PDF | "electricity and substrate for diamond film production"; "by 62−71% by sourcing wind or solar instead of global average electricity" | E-09.9 (indirect; film, not gem) |

### Not usable or blocked (2026-11-29)

| Candidate | Status |
|---|---|
| C5 Furberg et al. 2019 | SETAC Europe **poster**; the abstract gives no results on electricity dominance. Not cited. |
| C11 Maconachie and Conteh, "Stuck in transition? …" (Dec. 2024) | Manuscript read (p. 1); venue and peer-review status not shown. Not cited until the published version is confirmed. |
| ACS page for C4 | HTTP 403; the open-access Chalmers copy was used instead (same version of record). |
| kimberleyprocess.com core-document page | HTTP 404. |
| C1, C2 (commissioned footprint studies) | Not opened this session (COI; lower priority than independent LCAs). |
| C12 (GIA/Tracr) | Not opened this session. |

## How to complete verification (next session or a human)

For each candidate: open the URL, confirm the claim at a page or section, copy a verbatim quote of at most 25 words, check the metadata against the version of record, record the funder, and only then add a bib entry and swap the matching `\needsource{E-09.x}` in `chapters/04-environment-ethics.tex` for `\cite{}`.

## Candidates (existence only, NOT verified)

The URLs come from search results. Titles are as the search results displayed them. Authors, years, DOIs and figures are what the search summaries reported, and **must all be re-checked**.

| # | Candidate | URL | Expected tier | Funder / COI (as reported, unchecked) | For marker |
|---|---|---|---|---|---|
| C1 | Trucost, report for the Diamond Producers Association, "The Socioeconomic and Environmental Impact of Large-Scale Diamond Mining" (2019, per snippets) | https://lucaradiamond.com/site/assets/files/4832/the-socioeconomic-and-environmental-impact-of-large-sca.pdf | 5 | **COI: commissioned by the Diamond Producers Association (mining producers).** The snippet says the public report is an extract of an internal analysis and uses proprietary methods. The copy found is hosted by a producer. | E-09.3, E-09.10 |
| C2 | Sphera statement (hosted by Pandora) on lab-grown CVD footprint | https://pandoragroup.com/-/media/Files/Sustainability/Brilliance/Sphera-statement.pdf | 5 | **COI: hosted by a lab-grown jewellery retailer, and the commissioning relationship is unconfirmed.** The snippet says Sphera itself notes that a complete sector LCA would be needed. | E-09.6, E-09.9, E-09.10 |
| C3 | Rapaport Magazine, "A Pair of Carbon Footprints: Setting the Bar for Natural and Lab-Grown" | https://rapaport.com/magazine-article/a-pair-of-carbon-footprints-setting-the-bar-for-natural-and-lab-grown | 6 (trade press) | Trade press. Use only to find the primary studies. | E-09.10 |
| C4b (V3) | Furberg, A., *Screening Environmental and Human Health Impacts of Natural Diamond Mining and Processing*, Scientific Report 2020:03, Chalmers University of Technology (CC BY-NC-ND), `furberg2020natural`; full text read by the orchestrator (pdftotext) | https://research.chalmers.se/publication/520930/file/520930_Fulltext.pdf | 3 (academic report, not peer-reviewed) | Funding (acknowledgement, verbatim): "The funding from Adlerbertska Research Foundation and the Swedish Foundation for Strategic Environmental Research (Mistra) is gratefully acknowledged." Quotes: "Large-scale diamond mining requires considerable amounts of energy and generates large amounts of tailings." / "About one fifth of the global diamond production originates from artisanal mining" / "about 1.3 life days are lost per carat of natural diamond produced globally" (Summary); "on average 13 million ton of ore must be processed in order to produce 1 ton of diamonds (Marinescu et al., 2016)" (§2.4, secondary figure); "Artisanal and small-scale mining relies on unskilled workforces, which apply rudimentary tools and techniques" and "adverse environmental impacts, including air and water pollution, deforestation and land degradation" (§2.4); crushing, scrubbing, separation and recovery steps (§2.4) | ch. 2, ch. 4 |
| C4 | Furberg, Arvidsson et al., "Life Cycle Assessment of Synthetic Nanodiamond and Diamond Film Production", *ACS Sustainable Chem. Eng.* (2024, per snippet; reported DOI 10.1021/acssuschemeng.3c05854) | https://research.chalmers.se/en/publication/539385 | 1 | Academic (Chalmers). **V3 check (2026-11-29, Crossref API record for DOI 10.1021/acssuschemeng.3c05854, read by the web-fetch agent):** authors exactly Anna Furberg and Rickard Arvidsson (no "et al."); vol. 12, no. 1, pp. 365–374, 2024; licence CC BY 4.0; funder field: Telefonaktiebolaget LM Ericsson; Stiftelsen för Miljöstrategisk Forskning (Mistra); KTH Climate Action Center; KTH Digital Futures. Funding statement (read in the Chalmers version of record, pdftotext, prompt 15, verbatim): "The financial support from Mistra Environmental Nanosafety Phase II, funded by the Swedish Foundation for Strategic Environmental Research (Mistra), is gratefully acknowledged. A.F. also acknowledges the financial support from Ericsson, KTH Digital Futures and KTH Climate Action Center." Abstract (verbatim): "this comes at the expense of increased mineral resource scarcity impacts at 57−73%". **Scope caveat:** it covers CVD diamond *film* and nanodiamond, not gem diamonds. | E-09.5, E-09.9, E-09.24 (indirect only) |
| C5 | Larsson, Zackrisson, Fransson, Furberg, Arvidsson, Molander, "Life Cycle Environmental Impacts of Synthetic Diamond Production" (HPHT vs MW-CVD, cradle-to-gate) | https://research.chalmers.se/en/publication/510513 | 1–2 (venue unconfirmed: possibly a poster) | Academic. Not checked. | E-09.5, E-09.24 |
| C6 | US FTC, Guides for the Jewelry, Precious Metals, and Pewter Industries, final rule, 83 Fed. Reg. 40665 (16 Aug. 2018) | https://www.govinfo.gov/content/pkg/FR-2018-08-16/html/2018-17454.htm | 4 | Government regulator. No COI. | E-09.17 |
| C7 | US FTC press release, "FTC Sends Warning Letters to Companies Regarding Diamond Ad Disclosures" (Apr. 2019) | https://www.ftc.gov/news-events/news/press-releases/2019/04/ftc-sends-warning-letters-companies-regarding-diamond-ad-disclosures | 4 | Government regulator. No COI. Search summaries disagree on which recipients were warned about "eco-friendly" claims, so check the letters themselves: https://www.ftc.gov/system/files/documents/foia_requests/letters_to_diamond_companies.pdf | E-09.18 |
| C8 | Kimberley Process Certification Scheme core document (2002), as reproduced by the WTO import-licensing site | https://www.importlicensing.wto.org/sites/default/files/members/64/Kimberley%20Process%20Certification%20Scheme%202002_01.11.2002.pdf | 4 | Intergovernmental scheme. Prefer the KP's own current text (https://kimberleyprocess.com). | E-09.11, E-09.13 |
| C9 | Global Witness, "Global Witness leaves Kimberley Process, calls for diamond trade to be held accountable" (Dec. 2011) | https://www.globalwitness.org/archive/global-witness-leaves-kimberley-process-calls-diamond-trade-be-held-accountable | NGO (not in the tier table; treat as Tier 6 for the event, as a primary statement of position) | Advocacy NGO. Its position is its own. | E-09.12 |
| C10 | IMF, Botswana 2024 Article IV Consultation (press release and staff report) | https://www.imf.org/en/news/articles/2024/09/09/pr-24321-botswana-imf-executive-board-concludes-2024-article-iv-consultation | 4 | Intergovernmental. No COI. The diamond share of exports or revenue hasn't been confirmed. | E-09.21 |
| C11 | Maconachie and co-authors, artisanal diamond mining and livelihoods in Kono, Sierra Leone (2011 and 2024, per snippets; venues unconfirmed) | https://eprints.lancs.ac.uk/id/document/130072 | 1 (if peer-reviewed) | Academic. Not checked. | E-09.20 |
| C12 | GIA, "Provenance, Powered by Tracr" service page | https://www.gia.edu/prov-t | 3/5 | **COI: GIA reportedly holds an equity stake in Tracr (per trade press, unchecked).** The service is vendor-described. | E-09.14 |

## Rejected or deprioritised in this session

| Candidate | Reason |
|---|---|
| National Geographic, ABC7, Irish Examiner, FashionNetwork, Mining.com articles on "how green is your diamond" | Tier 6 news. They can't be the sole evidence for a figure. Use only to find primary studies. |
| International Gem Society figure (511 kg CO2e per polished carat, as quoted in news) | Secondary. The snippets suggest the figure traces back to the commissioned Trucost/DPA work (C1). Cite the origin, not the relay. |
| JCK Online, National Jeweler, TÜV SÜD, Arnold & Porter, Mondaq summaries of the FTC Guides and letters | Secondary commentary. The primary FTC documents (C6, C7) exist. |
| Al Jazeera, UPI, VOA, CFR blog, Daily Maverick on the Global Witness exit | News or commentary. The primary statement (C9) exists. |
| Harvard Extension master's thesis on NGOs and the Kimberley Process (dash.harvard.edu) | A master's thesis isn't peer-reviewed. Low tier. |
| OCCRP feature on Sierra Leone artisanal diamonds | Investigative journalism (Tier 6). Its employment estimate isn't primary. |
| Accenture Tracr case study | Vendor marketing (excluded as evidence). |
| Wikipedia (Kimberley Process) | Excluded by protocol §2. |
| IDEA publication citing a 2023 Botswana export share | Secondary. Trace the figure to the IMF or World Bank (C10). |

## Search log (WebSearch, 2026-11-28)

1. `life cycle assessment lab-grown diamond mined diamond peer-reviewed greenhouse gas per carat`: about 10 hits, none peer-reviewed.
2. `"life cycle assessment" synthetic diamond CVD journal article ...`: Chalmers records (C4, C5).
3. `FTC Jewelry Guides 2018 revision laboratory-grown diamond "synthetic" 16 CFR Part 23`: C6.
4. `Kimberley Process critique Partnership Africa Canada Global Witness withdrawal ...`: C9.
5. `FTC warning letters lab-grown diamond sellers environmental claims eco-friendly 2019`: C7.
6. `Kimberley Process Certification Scheme core document definition "conflict diamonds" ...`: C8.
7. `artisanal diamond mining livelihoods peer-reviewed Sierra Leone OR DRC ...`: C11.
8. `Botswana diamonds share of exports government revenue IMF Article IV OR World Bank`: C10.
9. `Trucost Diamond Producers Association 2019 report ... per carat methodology`: C1.
10. `diamond provenance traceability blockchain Tracr review peer-reviewed geographic origin ...`: C12. No peer-reviewed origin-determination source was found.

**Gaps:** I found no peer-reviewed comparative LCA of gem-quality mined and laboratory-grown diamonds. The search terms for the next session are in `docs/research/search-plan.md` (E-09).
