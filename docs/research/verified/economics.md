# Verified Sources: Economics and Market Research (E-06, E-07, E-08, E-10)

- **Session:** V2 economics and market research specialist, 2026-11-28
- **Protocol:** `docs/research/source-verification-protocol.md` §4
- **Result (2026-11-28):** 0 verified sources. **Update 2026-11-29 (prompt 10): 4 verified sources**, see below.

## Verified 2026-11-29 (WP2 session, prompt 10)

Fetched through the `web-fetch` agent (per-fetch approval, D72). Claims checked against the text that was actually retrieved.

| Key | Source | What was read | Verbatim excerpt (≤25 words) and location | Supports |
|---|---|---|---|---|
| `eco-kp2024summary` | Kimberley Process, *Annual Global Summary: 2024 Production, Imports, Exports and KPC Counts* | Full single-page table (PDF rendered) | Totals row: "107,903,013.87" cts, "$9,533,237,234.07" production; imports "288,691,882.65" cts. India imports "114,308,772.21". Dated "10/14/2026". | E-07.1, E-07.4 |
| `eco-ftc16cfr2312` | 16 CFR § 23.12 (eCFR renderer API) | Full section | (a) diamond is "a mineral consisting essentially of pure carbon crystallized in the isometric system"; (c)(3) disclosure must convey "that the product is not a mined stone" | E-09.17, E-04 (definition) |
| `eco-ftc2018guides` | FTC, final rule, 83 FR 40665–40675 (16 Aug. 2018) | HTML full text | "Based on changes in the market" (Diamond Definition); lab-created products with "essentially the same optical, physical, and chemical properties as mined diamonds" | E-09.17 |
| `eco-keech2020materialism` | Keech, Morrin, Podoshen, *J. Consumer Marketing* 37(5):579–590, 2020, doi:10.1108/JCM-09-2018-2876 | Publisher abstract only (paywall) | "a positioning strategy stressing product ethicality is more effective for low materialism consumers" | E-08.1 |

### Still blocked or not usable (2026-11-29)

| Candidate | Status |
|---|---|
| USGS MCS 2026 Diamond (industrial) and Gemstones PDFs | HTTP 403 for automated fetch. **Needs a human** to download and check (or provide the PDFs locally). |
| Huang, Wang, Zhang, "Comparative analysis and price modelling of natural and lab-grown diamonds", *Int. J. Electronic Marketing and Retailing* 18(5), 2026, Inderscience; DOIs 10.1504/ijemr.2026.155557 (pp. 1–25) and 10.1504/ijemr.2026.10079465 (both listed by Crossref) | Metadata confirmed via Crossref; landing pages returned empty, abstract and findings **not read**. Not cited. Strongest peer-reviewed lead for E-07 price gap. |
| Fisher and Lee, arXiv:2312.11496 (2023) | Opened. Abstract does not cover lab-grown pricing or resale (a search summary had claimed so). Preprint; rejected for E-07. |
| Schraffl et al., SIM 2025 proceedings | Not opened this session. |
| "Product differentiation as a mediator…", Learning Gate (EAST journal) | Not opened; publisher peer-review quality must be checked before use. |

## Why nothing was verified on 2026-11-28

`WebSearch` worked in this session, but every `WebFetch` call was **denied** by the permission system ("don't ask" mode). Under `CLAUDE.md`, a denied operation is recorded and never worked around, so no other fetch route (a fetch subagent, `curl`, or a browser) was used.

Without opening a source, a claim can't be confirmed (protocol §4 steps 2–4). The search results came as tool-generated summaries, not verbatim publisher text. They establish at most that a document **exists at a URL**. No author, title, number, or quote below has been checked against the source, so none of it may be cited. All economics claims in `chapters/03-economics.tex` keep `\needsource{}`.

## Candidates for the next session (existence only, NOT verified)

These are places to start. The URLs appeared in search results on 2026-11-28. Metadata and claims must be checked against the version of record before use.

| Topic | Candidate (as listed in search results) | URL | Expected tier | Notes |
|---|---|---|---|---|
| E-06 / E-07 | USGS, *Mineral Commodity Summaries 2026*: Diamond (industrial) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-diamond.pdf | 4 | Synthetic industrial diamond production by country. Industrial, not gem quality, so check how it applies to the gem market. |
| E-07 | USGS, *Mineral Commodity Summaries 2026*: Gemstones | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gemstones.pdf | 4 | May cover laboratory-created gem production and U.S. trade. The search summary mentioned the closure of a U.S. producer, which is unconfirmed. |
| E-07 | Kimberley Process, *2024 Annual Global Summary* (natural rough production and trade) | https://kimberleyprocessstatistics.org/static/pdfs/public_statistics/2024/2024GlobalSummary.pdf | 4 | Natural rough only. The search tool reported that the PDF text extraction returned only headers, so the figures need to be read from the table. |
| E-07 | GIA, "Laboratory-Grown Diamonds: Demand Rises, Prices Fall" | https://www.gia.edu/gia-news-research/lab-grown-diamonds-demand-rises-prices-fall | 3 (COI) | GIA grades both categories. Flag the commercial interest for market claims. |
| E-05 / E-07 | U.S. FTC Jewelry Guides, 16 CFR § 23.12, and the 2018 revision notice in the *Federal Register* 83(159) | https://www.law.cornell.edu/cfr/text/16/23.12 ; https://www.govinfo.gov/content/pkg/FR-2018-08-16/html/2018-17454.htm | 4 | Cite the eCFR or the Federal Register, not the Cornell mirror. Mostly relevant to terminology (`ch:environment`). |
| E-08 | Schraffl, Mazzù, and Baccelloni, SIM 2025 conference proceedings, pp. 215–220 (purchase intention, lab-grown vs natural) | https://iris.luiss.it/retrieve/fb800c23-a0e1-48fc-9c14-8b36689d7896/SIM-2025-proceedings-final-215-220.pdf | 1–2 (check the peer-review status of the proceedings) | The authorship and page range come from a search summary and are unconfirmed. |

## V3 addition (2026-11-29, prompt 15)

`yougov2025labgrown`: K. Shah, "Who's buying lab-grown diamonds in the UK?", YouGov, 7 May 2025 (read by the web-fetch agent). **Tier 5 commercial poll**; cited only qualitatively as an illustration of H5. Its figures are NOT used in the report (EV6: no figure from Tier 5–6 alone). This supersedes the V2 "Not opened" note for YouGov below. Method (verbatim): "conducted online on 17-22 April 2025", 2,079 UK adults, weighted to ONS estimates. Quotes: "three in ten (29%) say they are likely to purchase a lab-grown diamond in the future"; "Half of 18-24 aged adults (49%) say they'd consider buying lab-grown"; "down to 35% for 35-44s, 20% for 45-54s, and just 17% for over-55s"; "Just 23% of all respondents agree that lab-grown diamonds are better for the environment."

## V4 additions (2026-11-29, prompt 17)

| Key | Citation (verified fields) | Read | Quotes (location) | Tier / COI |
|---|---|---|---|---|
| `zhdanov2024capex` | V. Zhdanov, L. Andrzejewski, J. Bondareva, S. Evlashin, "Comparative analysis: CapEx in diamond mining versus diamond growing, based on open data sources and experimental results," *Heliyon* 10(12):e32817, 2024, DOI 10.1016/j.heliyon.2024.e32817, CC BY-NC | PMC11225839, web-fetch agent (verbatim, funding section not reached) | "HPHT diamonds require on-time CapEx of 500–833 US$ per carat annually"; "MP CVD diamonds demand 549–1648 US$ per carat annually" (Abstract); "mining is superior in terms of on-time CapEx per annualized carat" (§4); "a $500 million on-time investment for 51 % of 4,5 million-carat-per-year-project is $217/annu." (§3.3); "The productivity of such a press is about 1200–2400 carats per year" (§3.1); "The CapEx for one 2.45-GHz MP CVD reactor starts from $200 thousand and can go up to $600 thousand" (§3.2); data: De Beers public reports; own MP CVD experiments; HPHT data "shared … voluntarily" (§2.2, §3.1) | 1 (peer-reviewed) / mining data from a producer's reports; HPHT data from private factories |
| `shor2014auctions` | R. Shor, "Rough Diamond Auctions: Sweeping Changes in Pricing and Distribution," *Gems & Gemology* 50(4), Winter 2014 (pages/DOI not printed on the page) | gia.edu HTML, web-fetch agent | "Through nearly all of the last century, the company commanded 75–80% of world rough diamond sales" (Background); 2012: "approximately 40% by value and 29% by volume"; "By 2010, as much as 20% of all rough production worldwide was being sold through some form of auction" | 3 / GIA journal |
| `imf2025botswana` | IMF, *Botswana: 2025 Article IV Consultation…*, IMF Country Report No. 25/325, Dec. 2025 | Official PDF, pdftotext by the orchestrator, Box 1 (PDF p. 15) | "The main suppliers of lab-grown diamonds are Chinese and Indian manufacturers."; "emerged in the diamond market landscape around 2015 with under 1 million rough carats; in 2025, they are expected to produce 25 million rough carats for jewelry" (footnote: Zimnisky, State of the Diamond Market, Oct. 2025); "Wholesale lab-grown diamond prices have fallen by 90 percent since 2019, allowing lab-grown diamonds to be sold at lower prices for relatively high gross margins in the retail market, of around 80 percent, according to diamond industry analyst Zimnisky" (full sentence, V4 Red Team RT4V-04) | 4 relaying 5: figures cited only with the analyst attribution (EV6) |

Blocked in V4 (HTTP 403 or login): MDPI *Energies* 14(21):7062 (energy and water, mined vs synthetic), MDPI 2813-2432/4/4/25 ("Safe Haven Re-Evaluated"), MDPI *Sustainability* 13(8):4558 (ethical consumerism), *Humanities and Social Sciences Communications* s41599-024-03195-y. None is cited.

USGS (A24): the MCS 2026 PDFs (pubs.usgs.gov) and all ScienceBase data-release items returned HTTP 403 to automated access; data.gov catalog pages list only XML landing pages. No USGS figure is used.

## Rejected or deprioritised in screening

| Candidate | Reason |
|---|---|
| Trade-press price reports (JCK, Rapaport, Fortune, InStore, Mining.com, GJEPC *Solitaire*) on wholesale price declines | Tier 6, or Tier 5 relaying analyst price lists (for example Tenoris, Edahn Golan). They can never be the only support for a figure (protocol §2, §6.1). Trace them to the primary price list. Not opened. |
| Natural Diamond Council report on laboratory-grown price declines (via GJEPC) | A trade association for natural diamonds, so strong COI. Usable only with attribution and triangulation. Not opened. |
| Consumer surveys commissioned by De Beers, the Plumb Club, and MVI Marketing (via JCK and Rapaport) | Tier 5 industry surveys with a commercial interest, reported second-hand. Not opened. |
| YouGov UK article on lab-grown diamond buyers | A commercial poll (Tier 5). Not opened. Possible triangulation for E-08 later. |
| Master's theses (LUISS, Universidade Católica Portuguesa, Erasmus) | Not peer-reviewed. Excluded as evidence for E-08. |
| Statista pages | A secondary aggregator. Trace to the primary source (Kimberley Process). |
| skyjems.ca FTC "encyclopedia" page | A retailer page, excluded by protocol §2. |

## Next steps

1. In a session where `WebFetch` is allowed, or by a human, open the Tier 4 candidates first (USGS, Kimberley Process, FTC/eCFR). Then do a targeted scholarly search (Google Scholar, publisher sites) for peer-reviewed E-06 and E-08 work.
2. For each source, record the full metadata, a verbatim quote of at most 25 words, and its location, then add the `eco-` BibTeX entry to `references/economics.bib`.
