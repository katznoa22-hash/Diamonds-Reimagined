# Prompt 18: V4 Final Editorial and Visual Polish

- **Date:** 2026-11-29
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Avital's computer
- **Purpose:** Narrow polish of V4 at `1dd4c07` (not V5)
- **Result:** `docs/decisions.md` D102–D105; class v0.6.1; Figures 4.1 and 5.1; `figures/SOURCE.md`

A short verification prompt preceded it (confirm the V4 status, open the PDF; no changes were needed). Verbatim:

```text
Verify the final V4 status using existing results. Do not repeat research or redesign anything.

Confirm all mandatory V4 acceptance criteria, Red Team fixes, final QA, tests, lecturer requirements, and clean-clone verification.

Report any unresolved requirements or accepted limitations.

If all mandatory gates pass, finalize V4 using the existing safe-commit and safe-push workflows under Avital's identity, if not already done.

Verify that local main matches origin/main and the working tree is clean.

Open the final V4 PDF and its containing folder in Windows File Explorer.

Work autonomously within existing permissions. Preserve all security controls and previous versions.

Provide a concise final summary in English. Minimize tokens. Do not start V5.
```

---

```text
Perform a narrowly scoped final editorial and visual polish of V4 at checkpoint 1dd4c07, following an independent review of the actual PDF.

This is NOT V5. Preserve the existing ivory/champagne visual identity, class architecture, validated research, DDI model, and all security controls.

Address only the following:

1. Remove stale version-specific wording from the final report, particularly the V2 reference in Section 4.2 and outdated future-rewrite wording at the beginning of Chapter 9. Preserve genuine research limitations.

2. Prevent awkward mid-word hyphenation in chapter titles through appropriate line breaks.

3. Improve readability and contrast of small labels in existing scientific figures.

4. Use available whitespace to incorporate up to three tasteful, academically relevant visuals:
- Natural rough diamond.
- Laboratory-grown diamond crystals.
- A compact original 4Cs illustration.

Use properly licensed and attributed photographs or original scientifically accurate vector illustrations. Do not use fabricated photographs as scientific evidence.

5. Check whether the locally available USGS MCS 2026 gemstones and industrial diamond PDFs can support relevant existing claims. Integrate only verified, relevant evidence if the files are accessible. Do not repeat failed automated downloads.

6. Preserve the existing premium minimalist aesthetic. Do not redesign the cover or replace the existing visual identity.

7. Maintain the 36-numbered-page limit and all original lecturer and V4 acceptance criteria. Do not sacrifice readability or substantive content to fit additional visuals.

8. Ensure the AI-assistance disclosure accurately reflects the authors' actual participation.

Run the required final checks, inspect the rendered PDF, and finalize the polish within V4 through the existing authorized safe-commit and safe-push workflow.

Preserve previous checkpoints. Work autonomously within existing permissions. Minimize tokens and avoid redundant research or QA.

Open the updated final PDF and its folder.

Report changes, QA results, page count, commit status and any remaining limitations.

English only. Do not create V5.
```
