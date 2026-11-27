---
name: qa-cls-version
description: Check that the diamonds.cls version metadata (ProvidesClass, DiamondsClassVersion, DiamondsClassDate), the top entry of docs/cls-changelog.md, and the class version recorded in the last build log all agree. Use after any change to diamonds.cls, or as part of qa-super.
---

# qa-cls-version: class version consistency

Lecturer's skill name: **qa-cls-version**.

Every change to `diamonds.cls` must:
- bump `\DiamondsClassVersion` / `\DiamondsClassDate` **and** the `\ProvidesClass` line
- add a `## vX.Y (YYYY/MM/DD)` entry at the top of `docs/cls-changelog.md`
- be rebuilt, so that the log line `diamonds.cls: Ivory Elegance vX.Y` matches

Steps:
1. Run `py -B scripts/qa/qa.py cls-version`.
2. **FAIL** means a mismatch between the class metadata, its macros, or the changelog. **WARN** means the last build log came from a different class version; rebuild.
