---
name: qa-bidi
description: Check that the English-only Diamonds Reimagined sources contain no right-to-left (Hebrew/Arabic) text and no invisible bidirectional control characters that can corrupt PDF text order. Use after pasting text from other sources or editors, or as part of qa-super.
---

# qa-bidi: bidirectional text check

Lecturer's skill name: **qa-bidi**.

The report must be English only. Text copied from Hebrew interfaces, chat tools, or PDFs can carry invisible bidi marks (U+200E/F, U+202A–E, U+2066–9, U+061C) or RTL characters. These change how the text is ordered or break hyphenation and search.

1. Run `py -B scripts/qa/qa.py bidi`.
2. **FAIL** means RTL text or a bidi control character in `.tex`, `.cls`, or `.bib` files, or a control character anywhere. **WARN** means RTL text in Markdown docs.
3. Fix the source by deleting the stray character or translating the text, then re-run. Don't suppress the check.
