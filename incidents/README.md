# Incidents

Blameless incident reports from the multi-agent workflow. Create new reports with the `log-incident` skill, or by copying `TEMPLATE.md`.

Naming: `INC-YYYYMMDD-NN-short-slug.md`

## Index

| ID | Title | Severity | Status |
|---|---|---|---|
| [INC-20261127-01](INC-20261127-01-silent-font-fallback.md) | Silent font fallback (TeX Gyre never loaded, latent since class v0.1) | medium | resolved |
| [INC-20261127-02](INC-20261127-02-fixer-build-regression.md) | Unverified Fixer change broke the build (`\pretocmd` on biblatex's `\nocite`) | medium | regression resolved; **Fixer-can't-build cause open** (follow-up 2026-11-27, A15) |
| [INC-20261128-01](INC-20261128-01-c4-shrinkage-rewards-nondisclosure.md) | C4 evidence shrinkage (`eq:ddi-c4`) rewards non-disclosure when the footprint score is below the default (V2 Red Team RT-07) | high | resolved 2026-11-28 (formula fixed, pessimistic floor enforced in code; the fix changed the illustrative results, see report) |
