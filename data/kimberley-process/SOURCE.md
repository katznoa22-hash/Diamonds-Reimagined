# Source: Kimberley Process 2024 production by country

- **File:** `kp-2024-production.csv`
- **Source:** Kimberley Process Certification Scheme, *Annual Global Summary: 2024 Production, Imports, Exports and KPC Counts*, summary report dated 10/14/2026. BibTeX key `eco-kp2024summary` (`references/economics.bib`).
- **URL:** https://kimberleyprocessstatistics.org/static/pdfs/public_statistics/2024/2024GlobalSummary.pdf
- **Retrieved:** 2026-11-29 (WP2 session, prompt 10), via the project's per-fetch-approved web fetch.
- **Method:** transcribed by hand from the rendered single-page PDF table, "Production" columns (Volume, cts; Value, US$). Only participants with non-zero production are included; zero rows are omitted. No values were changed or rounded.
- **Integrity check:** the column sums equal the printed "Totals" row exactly (107,903,013.87 ct; US$ 9,533,237,234.07), checked with Python on 2026-11-29.
- **Scope:** natural rough diamonds reported by KP participants, year 2024, country level. It contains no laboratory-grown production, because the KP defines a diamond as a natural mineral (`env-kpcs2002core`).
- **Used in:** `chapters/03-economics.tex` (`sec:value-chain`); evidence register rows E-07.1 and E-07.4.
