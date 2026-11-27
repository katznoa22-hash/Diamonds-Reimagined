---
name: qa-table
description: Check every table in the Diamonds Reimagined chapters for professional, consistent formatting (booktabs rules, ivorytable environment, captions above, tab: labels). Use after adding or editing tables, or as part of qa-super.
---

# qa-table: table quality check

Lecturer's skill name: **qa-table**.

1. Run `py -B scripts/qa/qa.py table`.
2. **FAIL:**
   - `\hline`
   - a table without `\caption` or `\label`
   - a label that doesn't start with `tab:`
3. **WARN:**
   - vertical rules in the column spec
   - a raw `table` environment instead of `ivorytable`
4. Table style lives in `diamonds.cls` (`ivorytable`: caption above, booktabs, alternating pearl rows). Fix a style problem in the class and record it in `docs/cls-changelog.md`. Never add colours or spacing inside a chapter.
