# V1 Expert Committee: Diamond Materials Science and Manufacturing Technology

Role: materials science and manufacturing technology expert.
Scope: `chapters/02-technology.tex` and the technical side of the Diamond Decision Index (DDI).
Evidence status: written with external research access blocked and an empty `references/references.bib`. Nothing below is a verified finding. Every claim in the chapter carries a `\needsource{}` marker, and no numbers, citations, or URLs were written.

## 1. Recommendations

### 1.1 Report architecture
1. **Put the technology chapter before the economics and decision chapters.** The rest of the report depends on one technical premise: natural and laboratory-grown diamonds are the same material, and they differ in growth history rather than substance. Every later chapter should be able to point back to `sec:properties` and `sec:identification` for that premise instead of restating it.
2. **Treat "treatment" as a third axis next to origin.** Natural, treated natural, as-grown laboratory-grown, and treated laboratory-grown are four distinct product states, and each has different disclosure implications. The consumer and economics chapters should use the same four-way vocabulary.
3. **Use one terminology table across the report.** Fix the terms *laboratory-grown*, *synthetic*, *simulant*, *treated*, *HPHT*, *CVD*, and *type Ia/Ib/IIa/IIb* once, ideally in the introduction or a glossary, and use them the same way everywhere. Inconsistent terminology is a common credibility problem in this subject.
4. **Keep the per-chapter "Critical Review Agenda" sections.** They turn the integrated literature review into something we can audit, because each `\needsource{}` maps to a question there.

### 1.2 DDI criterion: physical quality
- **Recommendation: score physical quality on the 4Cs *conditional on* a verified report, and do not give an origin premium or penalty in this criterion.** If the bulk-property equivalence claim holds up once it's verified, then origin isn't a physical-quality attribute. Putting origin here would double-count it with the preference and resale criteria.
- Sub-dimensions: cut quality (most decision-relevant, because it governs light performance), colour, clarity, carat weight, and, optionally, a durability flag for stones with features that are known to be at risk, such as surface-reaching fractures. That flag is for illustration only and needs `\needsource{}` before it's used.
- Make **grade uncertainty** explicit. Colour and clarity grades are ordinal and assigned by people, so the DDI should record which laboratory issued the grade and allow a tolerance band instead of treating grades as exact.
- **Treatment disclosure** should be an input here. A treated stone isn't physically inferior, but its colour grade depends on the treatment, and the user should see that.

### 1.3 DDI criterion: certification and traceability
- **Split it into two sub-scores, because they measure different things:**
  1. *Certification* asks whether there is a grading report from a recognised independent laboratory, whether it states origin, growth method, and treatment, and whether the stone carries a laser inscription that matches the report.
  2. *Traceability* asks whether there is chain-of-custody or provenance documentation from source to retail, and how strong it is (from no documentation, through self-declaration, to independently audited records).
- **Origin assurance is a property of the testing regime, not the stone.** The certification sub-score should reward documented screening or laboratory identification, and it should not reward an unverified seller claim.
- **Laser inscription is supporting evidence, not proof**, because it can be polished off. Weight it below the report itself.
- Natural and laboratory-grown stones get traceability in different ways. Laboratory production can in principle document the whole chain from the reactor onward, while natural supply chains vary a lot, especially for artisanal production. The criterion should score the *evidence* available, not the origin category.

## 2. Disagreements

1. **Integrated literature review (partial disagreement).** I support putting the review inside the thematic chapters, but only if it comes with (a) a short methods subsection somewhere central (search strategy, inclusion criteria, source-type hierarchy) and (b) a per-chapter review agenda like `sec:technology-review-agenda`. Without (a), an integrated review can read like selective citation, and reviewers can't check how complete it is. I recommend a short "Review Method" section in the introduction or methodology chapter instead of a standalone review chapter.
2. **"Physical quality" as a differentiating criterion (disagreement in framing).** If verification confirms that the two origins are equivalent in bulk properties, physical quality can't tell natural and laboratory-grown stones apart *as categories*. It can only tell individual stones apart. The report should say this openly rather than suggesting the criterion favours one origin, or the DDI will look biased.
3. **Missing criterion: disclosure and treatment status (suggestion).** At the moment, treatment falls between physical quality and certification. I recommend either an explicit sub-criterion under certification, or an explicit note that the physical-quality score applies to the *disclosed* state of the stone.
4. **Overlap between "environmental evidence" and manufacturing technology.** Energy source and process intensity for HPHT and CVD are manufacturing facts, while the impact assessment is environmental science. Agree on one boundary: this chapter describes processes qualitatively, and the environmental chapter quantifies impacts from verified life-cycle evidence. That way the same claim isn't sourced twice, possibly in inconsistent ways.

I have no disagreement with keeping purchase cost, consumer preferences, and economic uncertainty and resale as separate criteria.

## 3. Sources to consult (prioritised by type)

Organisations and journals only. No titles or URLs are given, so nothing here is fabricated.

| Priority | Source type | Named institutions or journals |
|---|---|---|
| 1 | Peer-reviewed gemmology | *Gems & Gemology* (Gemological Institute of America); *The Journal of Gemmology* (Gem-A, Gemmological Association of Great Britain) |
| 2 | Peer-reviewed materials science and physics | *Diamond and Related Materials* (Elsevier); *Carbon*; *Physical Review B*; *Journal of Applied Physics*; *Journal of Crystal Growth*; *Reports on Progress in Physics* (for review articles) |
| 3 | Peer-reviewed geoscience (natural formation) | *Reviews in Mineralogy and Geochemistry* (Mineralogical Society of America); *Elements*; *Lithos*; *Contributions to Mineralogy and Petrology*; *Economic Geology* |
| 4 | Grading laboratory technical documentation | GIA; IGI (International Gemological Institute); HRD Antwerp; Gübelin Gem Lab; Swiss Gemmological Institute SSEF; laboratory research notes and report-format descriptions |
| 5 | Standards and testing programmes | ISO (diamond-related standards and nomenclature); CIBJO (World Jewellery Confederation) Diamond Blue Book; Natural Diamond Council and De Beers Group technical and verification instrument programmes, plus independent instrument-testing schemes such as the ASSURE programme. Treat industry-funded programmes as interested parties |
| 6 | Regulatory and nomenclature sources | U.S. Federal Trade Commission (Jewelry Guides); European and national consumer-protection regulators; Kimberley Process Certification Scheme (for natural supply-chain documentation) |
| 7 | Industry and producer sources (lowest weight, always flagged) | Producer and trade-association publications. Use them only to describe claims, never as independent evidence |

### Suggested search queries
- `CVD diamond gem identification photoluminescence silicon-vacancy`
- `HPHT synthetic diamond inclusions sector zoning luminescence`
- `nitrogen aggregation kinetics diamond type Ia residence time`
- `diamond type classification nitrogen boron infrared spectroscopy`
- `HPHT annealing as-grown CVD diamond colour improvement`
- `synthetic diamond screening instrument performance testing false positive`
- `laboratory-grown diamond grading report nomenclature`
- `inter-laboratory consistency diamond colour clarity grading`
- `kimberlite emplacement diamond preservation ascent rate`
- `laser inscription diamond girdle removal repolishing`
- `diamond provenance traceability technology blockchain verification` (to assess the evidence, not to promote it)

## 4. Ten claims to verify first (in priority order)

1. Natural and laboratory-grown diamonds share crystal structure, hardness, density, refractive index, and dispersion within natural variation (bulk-property equivalence). *This underpins the whole report.*
2. Diamond type is defined by whether nitrogen and boron are present and by the aggregation state of nitrogen (Ia, Ib, IIa, IIb).
3. Most natural diamonds are type Ia, while laboratory-grown diamonds are mostly type IIa or Ib (type IIb is also produced). We need current proportions from a verified source.
4. Nitrogen aggregation requires long residence at high temperature and is therefore an indicator of natural origin.
5. CVD grows diamond at low pressure from a hydrocarbon-in-hydrogen plasma, and atomic hydrogen suppresses non-diamond carbon.
6. HPHT grows diamond from a metal solvent-catalyst onto a seed, which leads to possible metallic inclusions, magnetic response, and sector-dependent impurity zoning.
7. Post-growth HPHT annealing of CVD diamond to improve colour is common. We need its prevalence and disclosure practice.
8. Screening instruments use UV transmission or absorption and luminescence imaging to pass type Ia stones and refer others, and they are judged by false-pass and referral rates measured in independent tests.
9. Definitive laboratory identification combines infrared spectroscopy, photoluminescence spectroscopy, luminescence imaging, and examination of strain and inclusions. CVD-specific silicon-related defects are among the diagnostic features.
10. Laser inscriptions link a stone to its report but can be removed by repolishing, and grading laboratories differ in strictness and in how they report laboratory-grown stones.

## 5. Notes for the orchestrator
- I edited only `chapters/02-technology.tex` and created this file. I didn't run a build.
- The chapter uses `\needsource{}`, `ivorybox`, and one `ivorytable` (`tab:formation-routes`). The table's column spec uses `>{\raggedright\arraybackslash}p{...}` columns, because four columns of text would overflow as plain `l` columns. `array` is loaded through `xcolor`'s `table` option (colortbl). If the build complains, the problem is in the column spec.
- The original placeholder `\todo{}` was removed, and the chapter title changed from "Diamond Technology" to "Scientific and Technological Foundations", as instructed. The label `ch:technology` is unchanged.
