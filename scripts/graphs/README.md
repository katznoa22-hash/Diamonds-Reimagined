# Graph scripts

Each script here produces **original** figures from data in `data/` (with recorded provenance) and writes them **only** into `graphs/`.

- Run: `py scripts/graphs/<name>.py` (automatically allowed).
- Before each run, the guard (`scripts/hooks/guard.py`) checks the script for anything beyond plotting: `subprocess`, network modules, `shutil`, `os.remove`/`os.system`, `eval`/`exec`, `ctypes`, `pickle`, and similar. If any of these appear, the run **asks for approval**.
- This check reads the code as text only. It doesn't prove the script is safe, so review the code before committing it.
- Requirement: `matplotlib` (and probably `numpy`/`pandas`), which are **not installed yet**. Installing them needs approval; see `docs/approval-queue.md`.
