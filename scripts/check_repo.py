"""Repository integrity check: secrets, personal information, and unwanted files.

Used by scripts/safe-commit.ps1 (staged files) and scripts/safe-push.ps1 (outgoing commits + tracked files).

    py scripts/check_repo.py --staged          # files in the Git index
    py scripts/check_repo.py --all             # tracked + untracked-not-ignored files
    py scripts/check_repo.py --range A..B      # files changed in a commit range

Exit 0 = clean, 1 = findings (listed without printing any secret value), 2 = usage/Git error.
Standard library only.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 5 * 1024 * 1024

CONTENT_RULES = [
    ("GitHub token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})")),
    ("API key", re.compile(r"\b(sk-[A-Za-z0-9_-]{30,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35})")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("password assignment", re.compile(r"(?i)\b(password|passwd|secret|api_key|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com|anthropic\.com|example\.(com|org))"
                                 r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    # Username = any run of non-separator characters, so non-ASCII names are caught too (RT3-03, A27).
    ("personal home path", re.compile(r"(?i)\b[A-Z]:[\\/]+Users[\\/]+(?!Public\b|<|\[|…|\.\.\.)[^\\/\s\"'`|<>*]+"
                                      r"|/c/Users/(?!<|\[|…|\.\.\.)[^/\s\"'`|<>*]+")),
]
FORBIDDEN_NAMES = re.compile(
    r"(^|/)(\.env(\..*)?|.*\.(pem|key|pfx|p12|kdbx|ppk)|id_(rsa|ed25519|ecdsa)(\.pub)?|credentials.*\.json"
    r"|\.git-credentials|settings\.local\.json|hosts\.yml)$", re.IGNORECASE)
GENERATED = re.compile(
    r"(^|/)(__pycache__/|.*\.(aux|bbl|bcf|blg|fdb_latexmk|fls|log|out|run\.xml|synctex\.gz|toc|xdv|pyc))$"
    r"|^output/(?!\.gitkeep$)", re.IGNORECASE)
TEXT_SUFFIXES = {".md", ".tex", ".cls", ".bib", ".py", ".ps1", ".txt", ".csv", ".json", ".yml", ".yaml",
                 ".toml", ".cfg", ".ini", ".sty", ".gitignore", ""}
# Files allowed to *describe* these patterns (they hold regex sources, not real values).
SELF_EXEMPT = {"scripts/check_repo.py"}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def list_files(mode, rng=None):
    if mode == "--staged":
        out = git("diff", "--cached", "--name-only", "--diff-filter=ACMR")
    elif mode == "--range":
        out = git("diff", "--name-only", "--diff-filter=ACMR", rng)
    else:
        out = git("ls-files", "--cached", "--others", "--exclude-standard")
    return sorted({p for p in out.splitlines() if p})


def read_blob(path, staged):
    if staged:
        try:
            return subprocess.run(["git", "show", f":{path}"], cwd=ROOT, capture_output=True, check=True).stdout
        except subprocess.CalledProcessError:
            return b""
    p = ROOT / path
    return p.read_bytes() if p.is_file() else b""


def check(files, staged):
    findings = []
    for f in files:
        if FORBIDDEN_NAMES.search(f):
            findings.append((f, 0, "forbidden file type (secret/credential/local config)"))
        if GENERATED.search(f):
            findings.append((f, 0, "generated/build file should not be committed"))
        data = read_blob(f, staged)
        if len(data) > MAX_BYTES:
            findings.append((f, 0, f"large file ({len(data) // 1024} KiB > {MAX_BYTES // 1024} KiB)"))
        suffix = Path(f).suffix.lower() if Path(f).suffix else ""
        if f in SELF_EXEMPT or (suffix not in TEXT_SUFFIXES and not f.endswith(".gitignore")):
            continue
        text = data.decode("utf-8", errors="ignore")
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, rx in CONTENT_RULES:
                if rx.search(line):
                    findings.append((f, lineno, label))
    return findings


def main(argv):
    if not argv or argv[0] not in {"--staged", "--all", "--range"} or (argv[0] == "--range" and len(argv) != 2):
        print(__doc__)
        return 2
    try:
        files = list_files(argv[0], argv[1] if argv[0] == "--range" else None)
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"check_repo: git error: {e}")
        return 2
    findings = check(files, staged=argv[0] == "--staged")
    if findings:
        print(f"check_repo: {len(findings)} finding(s) in {len(files)} file(s):")
        for f, line, label in findings:
            print(f"  {f}:{line}: {label}" if line else f"  {f}: {label}")
        return 1
    print(f"check_repo: OK ({len(files)} file(s) checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
