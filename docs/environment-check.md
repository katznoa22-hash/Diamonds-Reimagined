# Environment Check

- **Date:** 2026-11-26
- **Workstation:** Noa's computer, Windows 11 Home (10.0.26200)
- **Project path:** `%USERPROFILE%\Diamonds-Reimagined` (the absolute path is left out for privacy)
- **Checked by:** Claude Code during initialization (prompt 01)

## Project isolation (Assignment 01)
- The project directory was **empty** before initialization: no files and no existing `.git`.
- It is a fresh top-level folder in the user profile and is not nested inside any other repository.
- No Assignment 01 folder sits next to it in the user profile. Assignment 01 was **not** found, read, or modified.
- A new, separate Git repository was created here (`git init -b main`).

## Tool verification

| Tool | Status | Version / detail |
|---|---|---|
| Git | ✅ OK | 2.56.0.windows.4 |
| Git identity | ✅ OK | `user.name` = `katznoa22-hash`; `user.email` is set (value not shown here) |
| Git credentials | ✅ OK | System credential helper is `manager` (Git Credential Manager 2.9.1); 1 stored `github.com` credential found (contents not read) |
| GitHub connectivity | ✅ OK | `git ls-remote` against a public GitHub repo succeeded |
| GitHub authentication | ⚠️ Partly verified | A stored credential exists, but its validity can't be confirmed without the GitHub CLI or an authenticated request. No authenticated request was made. |
| GitHub CLI (`gh`) | ❌ **Missing** | Not on PATH or in the standard install locations |
| Python | ✅ OK | 3.13.2 via the `py` launcher. Note: `python` resolves to the Microsoft Store alias, so use `py`. |
| pip | ✅ OK | 24.3.1 (`py -m pip`). A standalone `pip` command is not on PATH. |
| pytest | ⚠️ Not installed | Tests use the standard-library `unittest` instead |
| MiKTeX | ✅ OK | 25.12. Automatic package installation is enabled. |
| XeLaTeX | ✅ OK | MiKTeX-XeTeX 4.16 |
| Biber | ✅ OK | Available (used by the build) |
| latexmk | ❌ Not usable | Present, but fails: *"MiKTeX could not find the script engine 'perl'"* |
| Perl | ❌ Missing | Required only for latexmk |
| Fonts | ⚠️ **Corrected 2026-11-27** | Originally recorded as "✅ OK, TeX Gyre Pagella / Heros / Cursor". **That was wrong:** the font files were installed, but the class never loaded them, so builds silently used Georgia/Calibri until class v0.3. See `incidents/INC-20261127-01-silent-font-fallback.md`. |

## Build verification
`.\scripts\build.ps1 -Clean` ran **successfully**: xelatex → biber → xelatex ×2 produced `output/main.pdf` (8 pages, placeholders only).
The only LaTeX warning was `Empty bibliography`, which is expected because no sources have been added yet.

Two problems came up during setup and were fixed:
1. `\and` in `\author` caused a "Misplaced \crcr" error with the custom title page. Fixed by redefining `\and` locally in `\maketitle`.
2. Looking up TeX Gyre fonts by family name triggered failed MiKTeX font-generation attempts. Fixed by loading the fonts by file name.

## Missing dependencies and their impact

| Missing | Impact | Workaround / recommendation |
|---|---|---|
| GitHub CLI | Can't verify GitHub auth or create the repository from the terminal | Install it when the team is ready to publish (`winget install GitHub.cli`), then run `gh auth login`. Not needed yet. |
| Perl | `latexmk` doesn't work | `scripts/build.ps1` calls xelatex and biber directly. Optional: install Strawberry Perl. |
| pytest | None | `py -m unittest discover -s tests`. Optional: `py -m pip install pytest`. |

None of these was installed automatically, because the rules prohibit system changes without approval.

## Update 2026-11-27 (prompt 04)

### GitHub CLI: status of the installation
- Prompt 04 refers to an "existing GitHub CLI installation failure". **No installation attempt was made in any of this project's Claude Code sessions (prompts 01–04).** Prompt 01 only detected that `gh` was missing and proposed `winget install GitHub.cli` (queue item A1); prompts 02–03 kept it deferred.
- If someone tried the installation outside these sessions, its error output is **not available** in this repository. Reading system installer logs would mean going outside the project, which `CLAUDE.md` rule 4 forbids. So no error message is recorded here, and none is invented.
- Current state: `gh` is still unavailable. Running a shell check was not possible this session because `dontAsk` mode allows only allowlisted commands. `git remote -v` is empty and `.claude/approved-remote.json` does not exist.
- **No installation was retried** (prompt 04, task 11).
- **Human action:** if the installation failed, record the exact error from your terminal in `docs/approval-queue.md` item A1. Then choose a fix, such as the MSI installer from cli.github.com or `winget install --id GitHub.cli -e`, or create the repository through the GitHub website instead.

### LuaLaTeX
- The official engine is now LuaLaTeX (R2). Its presence and version could **not** be checked in prompt 04, because no allowlisted command runs `lualatex`. The MiKTeX 25.12 installation found in prompt 01 includes `pdflatex` and `xelatex` in `miktex\bin\x64`; `lualatex` was not checked then.
- `biblatex-ieee` **is** installed: v1.4g (`ieee.bbx`/`ieee.cbx` 2026-11-04), found by the XeLaTeX build on 2026-11-27.
