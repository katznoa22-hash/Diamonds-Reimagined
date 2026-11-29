# Proposal: `check_repo.py` home-path rule for non-ASCII usernames (RT3-03)

Status: **proposal only.** `scripts/*.py` is protected; apply after approval (A27).

## Problem
`scripts/check_repo.py:27` matches the username part of a home path with `[A-Za-z0-9._-]+`, so a profile folder with non-Latin letters (as on one team workstation) is not detected. Found by the V3 Red Team (RT3-03).

## Proposed change (line 27)
```python
    ("personal home path", re.compile(r"(?i)\b[A-Z]:[\\/]+Users[\\/]+(?!Public\b|<)[^\\/\s\"'`|<>]+"
                                      r"|/c/Users/[^/\s\"'`|<>]+")),
```
The username is any run of characters that are not path separators, whitespace, quotes, or table/markup delimiters, so Unicode names match while the existing `Public` and `<placeholder>` exceptions keep working.

## Regression test (add to `tests/`, protected)
```python
def test_home_path_non_ascii(self):
    rule = dict(check_repo.CONTENT_RULES)["personal home path"]
    root = "C:" + "\\" + "Users" + "\\"          # split so this file passes check_repo
    self.assertTrue(rule.search(root + "אב\\project"))
    self.assertFalse(rule.search(root + "Public\\x"))
```

## Note on split identifiers (RT3-02)
The leak in RT3-02 was a regex whose alternatives together reconstructed an address. A content rule cannot reliably catch that; the prevention is procedural (never paste personal identifiers into docs, even as search patterns), recorded in INC-20261129-01.
