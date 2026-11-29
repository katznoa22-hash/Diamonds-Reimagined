# Verified Sources: Technology and Grading (E-01 to E-05)

- **Session:** V2 WP1 (Avital), 2026-11-28, prompt 09
- **Protocol:** `docs/research/source-verification-protocol.md` §4
- **Method:** WebSearch for candidates, then WebFetch (approved per fetch, A20/D72) through the `web-fetch` agent. Only **verbatim** text returned by the fetch counts; model-summarised parts of a page were discarded. S1 was additionally read directly from the publisher PDF (pp. 96–97) by the orchestrator.
- **Result:** 5 sources verified for the specific claims below. Chapter 2 cites them; all other claims keep `\needsource{}`.

## Limitations (read before citing)

1. **Partial reads.** S2–S5 were read only up to ~51–55 % of the page text (fetch truncation). Claims located in the unread part are **not** verified.
2. **Single publisher.** All five are in GIA's journal *Gems & Gemology*. GIA grades both natural and laboratory-grown diamonds. Technical findings are used; GIA's statements about its own submissions are attributed to GIA in the text. Independent corroboration is open (Critical Review Agenda, item 10).
3. **Missing metadata.** Page ranges and DOIs for S2–S5 were not printed on the fetched HTML pages; the bib entries carry `% TODO(source)`. S1 pages (96–111) are confirmed from the PDF.
4. **Not verified in WP1** (V3 later verified the CVD silicon-vacancy feature, natural-diamond treatment, the 4Cs and simulants; see "V3 final additions"): FTC 16 CFR §23.12 (the eCFR URL redirected to a different host; not followed), nitrogen aggregation kinetics, the CVD silicon (737 nm) and 596/597 nm features, HPHT press types, mining and processing methods, the 4Cs, laser inscription, and screening-instrument error rates.

## Sources

| ID | Key | Citation (verified fields) | Read |
|---|---|---|---|
| S1 | `breeding2009type` | C. M. Breeding, J. E. Shigley, "The 'Type' Classification System of Diamonds and Its Importance in Gemology," *Gems & Gemology* 45(2), pp. 96–111, Summer 2009 | PDF pp. 96–97 (orchestrator) |
| S2 | `eatonmagana2016cvd` | S. Eaton-Magaña, J. E. Shigley, "Observations on CVD-Grown Synthetic Diamonds: A Review," *G&G* 52(3), Fall 2016 | ~55 % verbatim |
| S3 | `eatonmagana2017hpht` | S. Eaton-Magaña, J. E. Shigley, C. M. Breeding, "Observations on HPHT-Grown Synthetic Diamonds: A Review," *G&G* 53(3), Fall 2017 | ~57 % verbatim |
| S4 | `eatonmagana2024update` | S. Eaton-Magaña, M. F. Hardman, S. Odake, "Laboratory-Grown Diamonds: An Update on Identification and Products Evaluated at GIA," *G&G* 60(2), Summer 2024 | ~54 % verbatim |
| S5 | `shirey2013geology` | S. B. Shirey, J. E. Shigley, "Recent Advances in Understanding the Geology of Diamonds," *G&G* 49(4), Winter 2013 | ~51 % verbatim |

## Claim-to-quote map (verbatim excerpts)

| Claim in ch. 2 | Source | Quote |
|---|---|---|
| Type by N presence/absence, isolated vs aggregated, boron; type linked to colour and defects; determined by FTIR | S1 (abstract, p. 96) | "Diamonds are broadly divided into two types (I and II) based on the presence or absence of nitrogen impurities, and further subdivided according to the arrangement of nitrogen atoms (isolated or aggregated) and the occurrence of boron impurities." / "Scientists determine type using expensive FTIR instruments" |
| >95 % of natural diamonds type Ia, few Ib | S1 (p. 97) | "The vast majority (>95%) of natural diamonds turned out to be type Ia, and only a rare few were found to be type Ib" |
| Type II = no IR-detectable N; Ia = aggregated N | S4 | "a type II diamond contains no nitrogen detectable by infrared (IR) spectroscopy" / "a type Ia diamond shows the presence of aggregated nitrogen" |
| Natural D–N mostly Ia; colourless lab-grown all type II | S4 | "The overwhelming majority of natural diamonds in the D to N range are type Ia" / "all colorless laboratory-grown diamonds are type II" |
| Screening based on type | S4 | "Many screening approaches for colorless or near-colorless diamonds are based on the diamond's type." |
| UV-transparent / no FTIR N → send to lab | S3 (Box A) | "Colorless samples that are UV transparent or show no detectable nitrogen in their FTIR absorption spectra" … "should always be sent to a gemological laboratory for testing" |
| Natural formation >4 GPa, 950–1400 °C | S5 | "dictate formation pressures higher than 40 thousand atmospheres (4 GPa) and temperatures of 950–1400ºC" |
| Ages vs host magmas; three rare magma types | S5 | "diamond ages have proven to be up to billions of years older than their host magmas of kimberlite or lamproite" / "Diamonds are known to be carried to the earth's surface in only three rare types of magmas" |
| Lab-grown share many properties | S4 | "share many gemological and physical properties with their natural counterparts" |
| HPHT capsule, carbon source, metallic flux (Fe, Ni, Co); temperature gradient | S4, S3 | "HPHT growth takes place inside a capsule that includes the carbon source, a metallic flux" / "A molten metal catalyst (usually containing a mixture of Fe, Ni, Co, or other elements)" / "HPHT growth proceeds by creating a temperature gradient" |
| Cuboctahedral growth; metallic inclusions → magnetism; magnet test unreliable | S3 | "Instead, cuboctahedral growth predominates" / "These metallic inclusions can create a magnetic attraction." / "it is no longer a reliable test" |
| N getters (Al); boron → blue | S3, S4 | "'nitrogen-getters' such as aluminum in the growth system can reduce the incorporation of nitrogen" / "Blue HPHT synthetics result from the presence of boron within the growth chamber." |
| CVD: methane + hydrogen, microwave plasma, <1 atm, seed plates, layer by layer | S2, S4 | "a heated mixture of a hydrocarbon gas (such as methane, CH4) and hydrogen" / "very low pressures of less than 1 atmosphere in a vacuum chamber" / "flat, square-shaped seed plates" / "layer by layer on top of the seed plate" / "Microwaves are used to activate a plasma" |
| CVD striations in luminescence | S2 | "Thin striations of the luminescence are often visible" |
| CVD near-colourless typically type IIa | S2 | "typically low-nitrogen type IIa synthetic diamonds" |
| CVD HPHT-treated to remove brown | S2, S3 | "they are treated at HPHT conditions afterward to remove any brown coloration" / "Most near-colorless CVD synthetics are subsequently HPHT treated (to remove any brown coloration)" |
| 2024: CVD dominates GIA submissions; majority HPHT-treated (attributed to GIA) | S4 (abstract) | "CVD products now dominate the supply of laboratory-grown diamonds submitted for grading reports" / "the majority of these also undergoing post-growth HPHT treatment to remove their color" |
| CVD clarity comparable | S2 (abstract) | "with clarity grades comparable to those of their natural counterparts" |
| ID techniques: FTIR, PL, DiamondView, strain | S2, S3, S4 | "a combination of features in Fourier-transform infrared absorption (FTIR)" / "spectral features recorded mainly using photoluminescence (PL) spectroscopy" / "the DiamondView fluorescence imaging instrument has been an important diamond identification tool" / "weak, low-order, banded anomalous birefringence" |
| Screening limits | S4 | "there is no cost-effective or rapid screening tool that can definitively identify all laboratory-grown diamonds" / "some screening devices may not be able to refer simulants, incorrectly passing them as natural" / "Users must understand a screening instrument's scope and limitations" |

## V3 addition (2026-11-29): independent source S6

| ID | Key | Citation (verified fields) | Read |
|---|---|---|---|
| S6 | `may2000thinfilms` | P. W. May, "Diamond thin films: a 21st-century material," *Phil. Trans. R. Soc. Lond. A* 358(1766), pp. 473–495, 2000, DOI 10.1098/rsta.2000.0542 (metadata: Crossref) | Author's copy (University of Bristol), pp. 473–476, read by the orchestrator |

Not published by GIA; University of Bristol author. Quotes:

| Claim in ch. 2 | Quote (page) |
|---|---|
| Composed solely of carbon; tetrahedral network | "diamond is composed solely of carbon" (p. 473); "a tetrahedrally bonded carbon network results" (p. 474) |
| Metastability | "at room temperature and pressure, graphite is the thermodynamically stable allotrope of carbon" (pp. 473–474); "a large activation barrier separates the two phases preventing interconversion between them at room temperature and pressure" (p. 474, added V4 for RT4V-09); "diamond is said to be metastable, that is, kinetically stable but not thermodynamically stable" (p. 474) |
| Properties | "diamond is the hardest known material, has the highest thermal conductivity at room temperature, is transparent over a very wide wavelength range" (p. 473) |
| HPHT principle | "conditions are needed where diamond is the more stable phase" … "graphite is compressed in a hydraulic press … in the presence of a suitable metal catalyst" (p. 474) |
| Atomic hydrogen in CVD | "atomic hydrogen during the deposition process would lead to preferential etching of the graphite, rather than diamond" (p. 475); "the precursor gas (usually CH4) is diluted in excess of hydrogen" (p. 475) |

Checked but not usable this session: Ashfold et al., "Nitrogen in Diamond," *Chem. Rev.* 120(12):5745–5794, 2020, DOI 10.1021/acs.chemrev.9b00518 (Crossref metadata only; full text blocked or over the fetch size limit), so nitrogen aggregation and the SiV defect stay marked.

## V3 final additions (2026-11-29, prompt 15)

| Key | Citation / read | Claim in report | Quote (location) |
|---|---|---|---|
| `may2000thinfilms` (further use, ch. 1) | as S6 | Diamonds prized for scarcity; only available as stones or grit | "They were prized for their scarcity for centuries, and still remain a symbol of wealth and prestige to this day" (p. 473); "diamond was only available in the form of stones or grit" (p. 473) |
| `breeding2009type` (further use, ch. 2) | PDF pp. 98–100, read by the orchestrator | Type reflects history; B aggregates from two A centres; treatment of natural diamonds | "a diamond's type reflects its history, whether in nature or in the laboratory, or both" (p. 99); "This complex grouping is formed when two A centers combine" (p. 99); "HPHT processes may enhance type IIa brownish diamonds to appear colorless or pink" (p. 100); 595 nm band "commonly associated with laboratory irradiation and annealing of diamond to produce green, yellow, or pink colors" (p. 100) |
| `eatonmagana2016cvd` (further use, ch. 2) | GIA PDF GG-FA16, p. 222 (abstract) and p. 224, pdftotext by the orchestrator | SiV identification; silicon in gas | "by the detection of the silicon-vacancy defect using photoluminescence (PL) spectroscopy" (p. 222); "unless some other type of atom (such as nitrogen or silicon) is intentionally or unintentionally introduced into the gas mixture" (p. 224) |
| `may2025newhope` | May & Zulkharnay, *Phil. Trans. R. Soc. A* 383(2296):20230382, 2025, DOI 10.1098/rsta.2023.0382, CC BY; PMC12059586 read by the web-fetch agent (first ~25 % verbatim) | CVD gemstones; MWCVD for largest stones; HPHT for mass production in China | "the capability to fabricate very large single-crystal diamond (SCD) gemstones that are now challenging natural diamonds"; "MWCVD is preferred for the largest and purest gemstones" (§3d); "the high-pressure high-temperature (HPHT) method is the technique of choice for the majority of industrial mass production of SCD in China" |
| `gia2026simulants` | GIA 4Cs site, "Simulants, Moissanite and Lab-Grown Diamonds" (no date; read 2026-11-29 by the web-fetch agent). COI: GIA | Simulants not diamonds; same crystal structure, nearly the same properties | "While simulants may flash and dazzle like a diamond, it is important to know that they are not diamonds"; "completely unrelated to diamonds at the atomic level"; "Common simulants are often created with glass, moissanite and cubic zirconia (CZ)"; "the same crystal structure, consisting of tightly bonded carbon atoms" … "nearly the same chemical, optical and physical properties" |
| `gia2026fourcs` | GIA FAQ "What are the 4Cs?" (no date; read 2026-11-29). COI: GIA (definition only) | 4Cs definition | "Color, Clarity, Cut and Carat Weight are collectively called the 4Cs of diamond quality."; "Color measures a diamond's absence of color."; "Carat weight is the measurement of how much a diamond weighs in metric carats." |

### V4 additions (2026-11-29, prompt 17)

| Key | Citation / read | Claim in report | Quote (location) |
|---|---|---|---|
| `lu2021cvd` | Q. Lu, H. Gong, Q. Guo, X. Huang, J. Cai, "Gemological Characteristic Difference between Colorless CVD Synthetic Diamonds and Natural Diamonds," *Materials* 14(20):6225, 2021, DOI 10.3390/ma14206225, CC BY; PMC8538191 (web-fetch agent). China University of Geosciences and a CVD producer (Zhengshi Technology, which also supplied the samples); no GIA author; "The authors declare no conflict of interest." | Independent confirmation of CVD brown colour and HPHT treatment; lamellar vs ring-like growth; 737 nm not conclusive; 8 + 8 samples | "CVD synthetic diamonds with low color grade always show brown color and often have nitrogen" (§1); "Such brown diamonds are generally treated by HPHT … to render them from near-colorless to colorless" (§1); "CVD diamonds show lamellar growth structure, and natural diamonds show irregular ring-like growth structure" (Abstract); "the existence of a 737 nm absorption peak can only be used as a reference" … "not a conclusive characteristic" (§3.5); eight CVD and eight natural samples (§2.1, Table 1) |
| `gia2025converge` | GIA Staff, "Converge 2025 Speaker Presentations," *Gems & Gemology* 61(4), Winter 2025 (web-fetch agent); talk by a De Beers scientist (COI) | Assure Program: third-party testing; zero false-positive counts | "The Natural Diamond Council's (NDC) Assure Program verifies the performance of commercially available DVIs"; "All instruments are rigorously tested by an independent third-party laboratory using a standard methodology"; "Key metrics include false-positive rate (wrongly identifying a synthetic diamond as natural) and the referral rate (correctly identifying a stone that needs further testing)"; "Of the 32 DVIs tested in the first iteration of the Assure Program (2019), only 14 (32%) gave a 0% false-positive rate"; "15 out of 18 (83%) returned a zero false-positive rate". **The printed 32 % does not match 14/32; the report cites only the counts.** |
| `eatonmagana2024update` (pages) | Official GIA PDF (pdftotext) | pp. 146–167 | "GEMS & GEMOLOGY, Vol. 60, No. 2, pp. 146–167" |

Not usable: GIA "Identifying Lab-Grown Diamonds" page (timed out twice); Ashfold et al. 2020 (PubMed cookie gate; publisher blocked).

## Candidates for the next session (not verified)

- FTC Guides, 16 CFR §23.12: use the Federal Register 2018 notice (govinfo) or a human-opened eCFR page.
- S2–S5 full PDFs (linked from each article page) to verify the unread halves and obtain page ranges and DOIs.
- Independent (non-GIA) peer-reviewed sources on nitrogen aggregation, CVD silicon defects, and screening-instrument performance.
