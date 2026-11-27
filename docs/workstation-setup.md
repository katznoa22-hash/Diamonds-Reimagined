# Workstation Setup (e.g. Avital's computer)

Reference workstation: Noa's computer, verified 2026-11-27. Versions are the ones reported by the actual tools there.

## Required
| Component | Verified version (Noa) | How it was verified | Notes |
|---|---|---|---|
| Git | 2.56.0.windows.4 | `git --version` (prompt 01) | Set your **own** `user.name`/`user.email`. Commits must carry the real author (`CLAUDE.md`). |
| MiKTeX with **LuaLaTeX** | MiKTeX 25.12, LuaHBTeX 1.24.0 | first line of `output/main.log` (prompt 05) | Enable automatic package installation, or install `biblatex-ieee`, `tex-gyre`, `unicode-math`, `fontspec`, `titlesec`, `fancyhdr`, `enumitem`, `microtype`, `csquotes`, `booktabs`, `caption`, and `mwe` (smoke test only). |
| Biber | 2.21 | `output/main.blg` | Ships with MiKTeX |
| biblatex-ieee | 1.4g (2026-11-04) | build log | — |
| TeX Gyre fonts (Pagella, Heros, Cursor, Pagella Math) | MiKTeX `tex-gyre` | build log (`Font family 'texgyrepagella(0)' created`) | If they're missing, the class falls back to Georgia/Calibri **with a warning**, and `qa-typeset` reports a FAIL |
| Python | 3.13.2 | `py --version` (prompt 01) | Use the `py` launcher, not the Store `python` alias |
| matplotlib / numpy / pandas | 3.11.2 / 2.5.5 / 3.1.1 | `py scripts/graphs/env_check.py` (prompt 05) | `py -m pip install --user -r requirements.txt` |

## Not required
- **Perl / latexmk:** not used; `scripts/build.ps1` drives LuaLaTeX and Biber directly.
- **GitHub CLI (`gh`):** optional. On Noa's computer, the owner's installation attempt failed with **exit code 1603** (reported by the owner, prompt 05). It isn't needed: the shared repository can be created through the GitHub website.

## Check a new workstation
From the repository root:
```powershell
.\scripts\build.ps1                   # expect "Built output/main.pdf with LuaLaTeX ..."
.\scripts\build.ps1 -SmokeTest        # expect "Built output/qa/smoke/ieee-smoke.pdf with LuaLaTeX ..."
py -B -m unittest discover -s tests   # expect OK
py -B scripts/qa/qa.py super          # expect 0 FAIL
py scripts/graphs/env_check.py        # expect the three library versions above
```
The project's `.claude/settings.json` and guard hook come with the repository. Claude Code on the second workstation uses the same protections. The guard expects `py` to be on PATH; if it fails, tool calls are blocked (fail-closed).
