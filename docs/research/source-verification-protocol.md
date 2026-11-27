# Source Verification Protocol

- **Owner:** Academic Research and Citation Integrity expert (V1 expert committee)
- **Date:** 2026-11-27
- **Status:** In force from V1. Binding together with `CLAUDE.md` rules 1–3.
- **Session limitation:** This protocol was written in a session that had **no external research access** (web search and fetch were denied). It names **no** specific source. As of this date, no source has been verified, and `references/references.bib` contains no entries.

## 1. Purpose

Every factual claim and every quantitative figure in *Diamonds Reimagined* must trace back to a source that a person, or a tool-verified session, has actually opened and checked. This protocol sets out which sources are acceptable, how a source is verified, how it is recorded in BibTeX, and how a `\needsource{}` marker becomes a `\cite{}`.

## 2. Source hierarchy

Use the highest tier available for each claim. A lower tier can add context, but it can't override a higher tier on a factual point.

| Tier | Source type | Typical use | Restrictions |
|---|---|---|---|
| 1 | Peer-reviewed journal articles and peer-reviewed conference papers | Materials science, geology, growth methods, spectroscopy, peer-reviewed economics and consumer research | Prefer original research and systematic reviews to commentary. Check for retractions and errata. |
| 2 | Scientific institutions: national laboratories, geological surveys, university research groups, scholarly books from academic publishers | Formation, properties, production technology | Prefer the institution's own published reports to press releases about them. |
| 3 | Recognized gemological laboratories and associations (for example, the research journals and published grading standards of established grading laboratories and gemmological associations) | Grading, identification, detection of lab-grown stones, certification practice | Many of these bodies also sell grading services, so flag the commercial interest when the claim concerns the market (§3.5). |
| 4 | Government and intergovernmental bodies (statistical agencies, geological surveys, trade regulators, certification schemes such as the Kimberley Process, international standards bodies) | Production and trade statistics, legal definitions, disclosure rules, standards | Record the dataset edition and table. Note any change in definitions over time. |
| 5 | Credible industry and market publications (consultancy industry reports, trade-association reports, company annual reports, specialist trade press with a named methodology) | Market size, price indices, cost structure, company strategy | **Always flagged** for conflict of interest. Must be triangulated (§6.3). Never the only support for a contested claim. |
| 6 | News media | Recent events, dating when something happened, quoted statements | **Never the sole evidence for a figure.** Use only to point to a primary source or to report that an event took place. |

Excluded as evidence: retailer marketing pages, sponsored content, unattributed blogs, forum posts, social media, AI-generated text (including the output of this assistant), and content farms. Wikipedia and similar encyclopedias may be used **only** to find primary sources. They are never cited.

## 3. Acceptance tests for a source

A source is accepted only if it passes all five tests below. The outcome is recorded in the evidence register (`docs/research/evidence-register.md`).

1. **Authorship.** A named author, or a named institutional author, is identifiable. Anonymous material is rejected unless it is an official document of a Tier 4 body.
2. **Publisher.** The publisher, journal, or issuing body is identifiable and has editorial or peer-review standards appropriate to its tier. For journals, confirm the journal is genuine (indexed, not a predatory or hijacked title).
3. **Date.** The publication date, and the reference period of any data, are known. Market and price data older than about three years must be labelled with its year and isn't presented as current. Technology claims must reflect the state of the art at the time the report is written.
4. **Accessibility.** The source can be opened and re-checked by a reader: it has a DOI, a stable URL, an ISBN, or a standard number. Paywalled sources are acceptable if the verifier actually read the relevant passage (an abstract alone isn't enough for a specific figure).
5. **Conflict of interest.** Record who funded or commissioned the work and whether the issuer gains from the conclusion. Examples are trade associations for natural or lab-grown diamonds, producers, retailers, grading labs commenting on markets they serve, and certification bodies paid by the firms they certify.
   - Industry-funded and trade-association material **is allowed**. However, it must be flagged with `coi = yes` in the register and `% COI: <funder>` next to the entry in `references.bib`. It must also be triangulated against at least one independent source, or its claim must be presented explicitly as "according to <issuer>".
   - Life-cycle and environmental comparisons commissioned by one side of the natural versus lab-grown debate are always treated as COI material.

## 4. Verification procedure

Verification happens **only** in a session that can actually open the source: a human, or a web-enabled session whose tool calls are logged. The procedure is:

1. **Locate** the source using the search plan (`docs/research/search-plan.md`). Prefer the publisher's version of record, reached through its DOI.
2. **Open** the full text, or the specific table or dataset.
3. **Confirm the exact claim.** Check that the source says what the report will say. Record the **page, section, table, or figure number** where it says it, and copy a short supporting excerpt (at most two sentences) into the register's notes for the verifier's own reference. Don't copy it into the report unless it is quoted with attribution.
4. **Check the metadata** against the version of record: authors, title, venue, volume, issue, pages, year, DOI. Never take metadata from a search snippet or from an AI summary.
5. **Record the access date** (`urldate`, in ISO format `YYYY-MM-DD`) for every online source.
6. **Apply the acceptance tests** (§3) and record the result.
7. **Enter the source** in `references/references.bib` (§5) and update the register row: status `verified`, source key, verified by, date.
8. **Identify the verifier honestly.** In "verified by", record the name of the person, or "web session <date>" with a pointer to the agent-run record in `docs/agent-runs/`. Never record a person as the verifier unless that person did the check.

If any step fails (for example, the claim isn't in the source, the metadata doesn't match, or the full text can't be opened), the source isn't accepted. The register row stays `pending`, with a note.

## 5. BibTeX requirements (IEEE-complete)

The report uses `biblatex` with `style=ieee` and Biber, so the `biblatex` field names apply. Citation keys follow `firstauthorsurname` + `year` + `firstsignificanttitleword`, all lowercase ASCII (for example `surname2024word`). For an institutional author, use a short form of the institution's name.

### 5.1 Required fields by entry type

| Entry type | Required | Strongly recommended |
|---|---|---|
| `@article` | `author`, `title`, `journaltitle` (or `journal`), `year` (or `date`), `volume`, `pages` | `number`, `doi`; `url` + `urldate` if accessed online without a DOI |
| `@book` | `author` or `editor`, `title`, `publisher`, `location`, `year` | `edition` (if not the first), `isbn`, `doi` |
| `@incollection` / `@inproceedings` | `author`, `title`, `booktitle`, `publisher` (or `organization` for proceedings), `year`, `pages` | `editor`, `location`, `doi`, `eventdate`/`venue` for proceedings |
| `@report` (use `type = {techreport}` or a specific type such as `{Industry Report}`) | `author` (a person or `{{Institution Name}}` in double braces), `title`, `institution`, `year` | `number`, `location`, `url` + `urldate` |
| `@techreport` | Same as `@report` (it's an alias). Prefer `@report` with `type` for consistency. | as above |
| `@online` | `author` (person or institution), `title`, `url`, **`urldate`**, `year` or `date` (publication or last update) | `organization`, `note` for the dataset edition |
| `@standard` | `title`, `organization` (the standards body), `number` (the standard identifier), `year` | `type = {Standard}`, `version`/edition, `url` + `urldate` |
| `@dataset` / `@misc` (data tables only) | `author` (issuing body), `title`, `year`, `url`, `urldate` | `version`, `note` for the table or series used |

Additional rules:

- **`urldate` is mandatory** whenever a `url` is given. Online-only sources without it are rejected.
- **DOIs** go in `doi` without the `https://doi.org/` prefix. Don't also put the DOI resolver URL in `url`.
- **Titles** keep proper nouns and acronyms protected with braces, for example `{HPHT}`, `{CVD}`, `{Raman}`.
- **Institutional authors** go in double braces so Biber doesn't split them into first and last names.
- **COI flag:** put a comment line `% COI: <funder or issuer interest>` immediately above any entry that is Tier 5 or industry-commissioned.
- **Synthetic fixtures** in `tests/fixtures/*.bib` are never copied into `references.bib` and never cited.

### 5.2 The `note = {UNVERIFIED}` convention

- An entry may be staged in `references.bib` *before* full verification only if it carries `note = {UNVERIFIED}`. One example is a candidate found by a web session, whose metadata was copied from the publisher page but whose claim hasn't yet been checked against the full text.
- An entry marked `UNVERIFIED` **must not be cited** in any chapter. Because the IEEE style prints `note`, an accidental citation shows "UNVERIFIED" in the bibliography, which makes it visible.
- To promote an entry, complete §4, then delete the `note` (or replace it with real bibliographic notes) and update the register.
- At V4, `references.bib` must contain **no** `UNVERIFIED` entry that is cited. Uncited `UNVERIFIED` entries should be removed before submission.

## 6. Resolving a `\needsource{}`

`\needsource{<what a source must establish>}` (in `diamonds.cls` v0.4) prints "[source pending]" and is counted in a class warning at the end of the build.

1. **Write each marker with a register ID** as the start of its argument, for example `\needsource{E-05: what the source must establish}`. This makes every marker traceable to a register row. *(Recommendation. The class doesn't enforce it.)*
2. A marker is replaced by `\cite{key}` **only** after the source has been verified under §4, and the register row has the status `verified`.
3. If no acceptable source is found, the claim must be **rewritten, weakened, or removed**. It must not keep a citation to a weaker source than its tier requires. The other option is to restate it as an `assumption`, `illustrative` scenario, or `open question`, and label it explicitly as such in the text (for example inside an `ivorybox` titled "Assumption").
4. A `% TODO(source)` comment (CLAUDE.md rule 1) and a `\needsource{}` both mean the same thing: no claim may be left with neither a marker nor a citation.
5. The `\needsource` count from the build log is recorded at each version gate. V4 must have zero.

### 6.1 Handling quantitative figures

Every number in the report (prices, market size, production volume, growth rates, energy use, emissions, costs, shares) must carry the following, both in the register and in the text or a table note:

- **Unit** (for example USD per carat, carats, kWh per carat, kg CO2e per carat), and **currency year** for monetary values (nominal or real).
- **Reference year or period** of the data, not just the publication year.
- **Geography** (global, a country, a trading hub) and **market segment** (rough or polished, wholesale or retail, a size or quality band).
- **Methodology** of the original producer: survey, model estimate, customs data, company disclosure, or life-cycle assessment with its system boundary and functional unit.

Rules:

- **Prefer primary data** (official statistics, company filings, original measurements) to secondary summaries. If a secondary source is used, trace the number to its origin and cite the origin where possible.
- **No figure may rest on a single non-primary source.** A figure from a Tier 5 or 6 source needs either the primary source behind it or at least one independent corroborating source.
- **Don't mix** numbers with different units, years, segments, or methods in one comparison without stating and converting them explicitly.
- **Derived numbers** (for example ratios and growth rates calculated by the team) must be reproducible from cited inputs by a script or a stated formula. Data files go in `data/` with provenance (CLAUDE.md rule 3).
- **Illustrative numbers** used in the Diamond Decision Index scenarios must be labelled "illustrative" and must not be presented as market facts.

### 6.2 Handling disagreeing sources

- When credible sources disagree, **report the range** (lowest to highest credible value), cite each end, and explain the likely reason for the difference (method, boundary, year, segment, funder).
- Never pick the value that best fits the argument. If the report uses one value, for example as the base case in a model, state why, and test the others in the sensitivity analysis.
- Where disagreement follows a conflict-of-interest line (for example competing life-cycle claims from the natural and lab-grown sides), say so explicitly.
- Record disagreements in the register's notes column, and set the row to `open question` if the disagreement can't be resolved.

### 6.3 Triangulation

A claim backed by Tier 5 material counts as triangulated when at least one of the following is true:

- an independent source (a different funder and issuer, preferably Tier 1–4) supports the same claim, or
- the claim is attributed in the text ("according to <issuer>, …") and isn't used as a premise of the report's own conclusions.

## 7. Transparency about AI use

- AI assistants, including Claude Code, may help with search planning, drafting search queries, summarising a source the verifier has already opened, and checking BibTeX formatting.
- **AI output is never evidence.** A reference, figure, quotation, DOI, or URL suggested by an AI must be treated as unverified until a human, or a tool-verified web session, has opened the source and completed §4.
- A "tool-verified session" means the source was retrieved through a logged fetch or search tool call during the session, and the record of that run is kept in `docs/agent-runs/`. A model recalling a source from memory doesn't count as tool verification.
- The report's methodology section must disclose that AI assistance was used, for what, and how its outputs were verified.
- This session (2026-11-27) had no research access. Everything it produced in `docs/research/` is a **plan or template**. None of it is evidence.

## 8. Audit

- At each version gate, the red-team agent samples at least five `verified` register rows and checks that the cited source exists in `references.bib`, that the metadata is complete, and that the stated page or section is recorded.
- Proposed automated checks (they require a change to `scripts/qa/`, which needs approval; see `docs/committee/citation-integrity.md` §4): fail the build if a cited key has `note = {UNVERIFIED}`, if an `@online` entry lacks `urldate`, or if the `\needsource` count is non-zero in a `FINAL=1` build.
