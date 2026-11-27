"""QA checks for Diamonds Reimagined. Backend for the qa-* Claude Code skills.

    py -B scripts/qa/qa.py <check> [--final]

checks: super | bidi | table | code | img | typeset | infra | cls-version
  super        runs every check, writes output/qa/qa-report.md and .json
  --final      turns submission-only warnings (page count, \\todo) into FAIL

Read-only except output/qa/. Standard library only.
Exit codes: 0 = no FAIL, 1 = at least one FAIL, 2 = usage error.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QA_OUT = ROOT / "output" / "qa"
MIN_PAGES = 25
REQUIRED_SKILLS = ["qa-super", "qa-bidi", "qa-table", "qa-code", "qa-img", "qa-typeset", "qa-infra", "qa-cls-version"]
REQUIRED_AGENTS = ["detector", "fixer", "red-team", "incident-investigator"]
IMG_EXT = [".pdf", ".png", ".jpg", ".jpeg"]
# Same "not settled" signals as scripts/build.ps1 (RT-08).
UNSETTLED = [(r"Please \(re\)run", "build not settled (rerun requested)"),
             (r"Rerun to get", "build not settled (rerun to get references right)"),
             (r"Label\(s\) may have changed", "build not settled (labels changed)"),
             (r"There were undefined references", "undefined references at end of run")]
# Lua code in sources runs with file-system access under LuaLaTeX (RT-01).
LUA_CODE = re.compile(r"\\(directlua|latelua|luaexec|luadirect|luacode)\b|\\begin\{luacode\*?\}")
GRAPH_OUTPUTS = re.compile(r"^OUTPUTS\s*=\s*\[([^\]]*)\]", re.M)


class Report:
    def __init__(self, check):
        self.check, self.items = check, []

    def add(self, status, msg, where=""):
        self.items.append({"check": self.check, "status": status, "message": msg, "where": where})

    def ok(self, msg, where=""): self.add("PASS", msg, where)
    def warn(self, msg, where=""): self.add("WARN", msg, where)
    def fail(self, msg, where=""): self.add("FAIL", msg, where)


def rel(p):
    return str(Path(p).relative_to(ROOT)).replace("\\", "/")


def read(p):
    return Path(p).read_text(encoding="utf-8", errors="replace")


def tex_sources():
    files = [ROOT / "main.tex", ROOT / "diamonds.cls"] + sorted((ROOT / "chapters").glob("*.tex"))
    return [f for f in files if f.is_file()]


def strip_comments(tex):
    return re.sub(r"(?<!\\)%.*", "", tex)


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return set(out.splitlines())
    except (OSError, subprocess.CalledProcessError):
        return None


# ------------------------------------------------------------------ qa-bidi
RTL = re.compile(r"[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]")
BIDI_CTRL = re.compile(r"[\u200E\u200F\u202A-\u202E\u2066-\u2069\u061C]")


def check_bidi(final):
    r = Report("qa-bidi")
    files = tex_sources() + sorted((ROOT / "references").glob("*.bib"))
    docs = [ROOT / n for n in ("README.md", "PRD.md", "PLAN.md", "TODO.md")] + sorted((ROOT / "docs").rglob("*.md"))
    for f in files + [d for d in docs if d.is_file()]:
        for n, line in enumerate(read(f).splitlines(), 1):
            if BIDI_CTRL.search(line):
                r.fail("invisible bidirectional control character", f"{rel(f)}:{n}")
            if RTL.search(line):
                (r.fail if f.suffix in {".tex", ".cls", ".bib"} else r.warn)(
                    "right-to-left (e.g. Hebrew) text in an English-only file", f"{rel(f)}:{n}")
    if not any(i["status"] != "PASS" for i in r.items):
        r.ok(f"no RTL text or bidi control characters in {len(files)} TeX/bib and {len(docs)} doc files")
    return r


# ------------------------------------------------------------------ qa-table
def check_table(final):
    r = Report("qa-table")
    count = 0
    for f in sorted((ROOT / "chapters").glob("*.tex")):
        tex = strip_comments(read(f))
        for m in re.finditer(r"\\begin\{tabular\}\{([^}]*)\}", tex):
            count += 1
            if "|" in m.group(1):
                r.warn("vertical rules in column spec (booktabs style avoids them)", rel(f))
        if "\\hline" in tex:
            r.fail("\\hline used; use booktabs rules or the ivorytable environment", rel(f))
        for m in re.finditer(r"\\begin\{table\*?\}(.*?)\\end\{table\*?\}", tex, re.S):
            count += 1
            body = m.group(1)
            if "\\caption" not in body:
                r.fail("table without \\caption", rel(f))
            lab = re.search(r"\\label\{([^}]*)\}", body)
            if not lab:
                r.fail("table without \\label", rel(f))
            elif not lab.group(1).startswith("tab:"):
                r.fail(f"table label '{lab.group(1)}' must start with tab:", rel(f))
            r.warn("raw table environment; prefer ivorytable from diamonds.cls", rel(f))
        for m in re.finditer(r"\\begin\{ivorytable\}\{[^}]*\}\{([^}]*)\}", tex):
            count += 1
            if not m.group(1).startswith("tab:"):
                r.fail(f"ivorytable label '{m.group(1)}' must start with tab:", rel(f))
    if not any(i["status"] == "FAIL" for i in r.items):
        r.ok(f"{count} table construct(s) checked")
    return r


# ------------------------------------------------------------------ qa-code
def check_code(final):
    r = Report("qa-code")
    pys = [p for d in ("scripts", "tests") for p in sorted((ROOT / d).rglob("*.py")) if "__pycache__" not in p.parts]
    for p in pys:
        src = read(p)
        try:
            compile(src, str(p), "exec")
        except SyntaxError as e:
            r.fail(f"syntax error: {e.msg}", f"{rel(p)}:{e.lineno}")
            continue
        if not re.match(r'\s*(#.*\n)*\s*("""|\'\'\')', src):
            r.warn("no module docstring", rel(p))
        for n, line in enumerate(src.splitlines(), 1):
            if len(line) > 120:
                r.warn("line longer than 120 characters", f"{rel(p)}:{n}")
    for p in sorted((ROOT / "scripts").rglob("*.ps1")):
        if "$ErrorActionPreference = 'Stop'" not in read(p):
            r.warn("PowerShell script without $ErrorActionPreference = 'Stop'", rel(p))
    if not any(i["status"] == "FAIL" for i in r.items):
        r.ok(f"{len(pys)} Python file(s) compile")
    return r


# ------------------------------------------------------------------ qa-img
def png_width(p):
    data = p.read_bytes()[:24]
    return int.from_bytes(data[16:20], "big") if data[:8] == b"\x89PNG\r\n\x1a\n" else None


def find_image(name):
    for base in (ROOT / "figures", ROOT / "graphs", ROOT):
        cand = base / name
        for c in [cand] + [cand.with_suffix(e) for e in IMG_EXT]:
            if c.is_file():
                return c
    return None


def check_img(final):
    r = Report("qa-img")
    refs = []
    for f in tex_sources():
        tex = strip_comments(read(f))
        refs += [(m.group(1), f) for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex)
                 if "#" not in m.group(1)]
        refs += [(m.group(1), f) for m in re.finditer(r"\\ivoryfigure(?:\[[^\]]*\])?\{([^}]+)\}", tex)]
        # \ivoryfigure{file}{caption}{label}: the label must start with fig: (RT-09; simple captions only)
        for m in re.finditer(r"\\ivoryfigure(?:\[[^\]]*\])?\{[^}]+\}\{[^{}]*\}\{([^}]*)\}", tex):
            if not m.group(1).startswith("fig:"):
                r.fail(f"figure label '{m.group(1)}' must start with fig:", rel(f))
    for name, f in refs:
        img = find_image(name)
        if not img:
            r.fail(f"image '{name}' not found in figures/ or graphs/", rel(f))
        elif img.suffix.lower() == ".png" and (png_width(img) or 0) < 1200:
            r.warn(f"low-resolution PNG ({png_width(img)} px wide); prefer PDF/vector or >= 1200 px", rel(img))
    # Each generator declares its files explicitly: OUTPUTS = ["cost-curve.pdf", ...] (RT-09)
    declared = set()
    for p in (ROOT / "scripts" / "graphs").glob("*.py"):
        m = GRAPH_OUTPUTS.search(read(p))
        if m:
            declared |= set(re.findall(r"['\"]([^'\"]+)['\"]", m.group(1)))
        else:
            r.fail("graph generator does not declare OUTPUTS = [...]", rel(p))
    for g in sorted((ROOT / "graphs").glob("*")):
        if g.name != ".gitkeep" and g.name not in declared:
            r.fail("graph is not declared in any generator's OUTPUTS (must be original and reproducible)", rel(g))
    if not any(i["status"] == "FAIL" for i in r.items):
        r.ok(f"{len(refs)} image reference(s) resolved")
    return r


# ------------------------------------------------------------------ qa-typeset
def check_typeset(final):
    r = Report("qa-typeset")
    log = ROOT / "output" / "main.log"
    if not log.is_file():
        r.fail("output/main.log not found; run .\\scripts\\build.ps1 first")
        return r
    text = read(log)
    # RT-08: a log older than any source describes a different document
    sources = tex_sources() + sorted((ROOT / "references").glob("*.bib"))
    newest = max(sources, key=lambda p: p.stat().st_mtime)
    if newest.stat().st_mtime > log.stat().st_mtime:
        r.fail(f"build log is older than {rel(newest)}; rebuild before checking", "output/main.log")
    first = text.splitlines()[0] if text else ""
    if first.startswith("This is LuaHBTeX") or first.startswith("This is LuaTeX"):
        r.ok("compiled with LuaLaTeX", first[:60])
    else:
        r.fail("not compiled with LuaLaTeX (official engine)", first[:60])
    m = re.search(r"Output written on .*?\((\d+) pages?", text, re.S)
    pages = int(m.group(1)) if m else 0
    if pages >= MIN_PAGES:
        r.ok(f"{pages} pages (minimum {MIN_PAGES})")
    else:
        (r.fail if final else r.warn)(f"{pages} pages; the final report needs at least {MIN_PAGES}")
    for pat, label in [(r"LaTeX Warning: (Reference|Citation) .* undefined", "undefined reference/citation"),
                       (r"Missing character", "missing glyph in font")] + UNSETTLED:
        n = len(re.findall(pat, text))
        if n:
            r.fail(f"{label} ({n}x)", "output/main.log")
    # INC-20261127-01: the design fonts must actually be loaded, and a fallback is a defect
    if not re.search(r"Font family 'texgyrepagella", text):
        r.fail("TeX Gyre Pagella was not loaded (design font missing)", "output/main.log")
    if re.search(r"falling back to|Class diamonds Warning: TeX Gyre", text):
        r.fail("class reported a font fallback", "output/main.log")
    # RT-10: IEEE smoke fixture, if it has been built: style loaded, citations resolved, numeric labels
    smoke = ROOT / "output" / "qa" / "smoke"
    slog, sbbl = smoke / "ieee-smoke.log", smoke / "ieee-smoke.bbl"
    if slog.is_file():
        st = read(slog)
        if "ieee.bbx" not in st:
            r.fail("smoke test did not load the IEEE style", rel(slog))
        for pat, label in [(r"LaTeX Warning: (Reference|Citation) .* undefined", "undefined citation")] + UNSETTLED:
            if re.search(pat, st):
                r.fail(f"smoke test: {label}", rel(slog))
        if not sbbl.is_file() or len(re.findall(r"\\entry\{fixture-", read(sbbl))) != 3:
            r.fail("smoke test bibliography does not contain the 3 fixture entries", rel(sbbl))
    else:
        r.warn("IEEE smoke test not built (.\\scripts\\build.ps1 -SmokeTest)")
    over = len(re.findall(r"^Overfull \\[hv]box", text, re.M))
    if over:
        r.warn(f"{over} overfull box(es)", "output/main.log")
    if "Empty bibliography" in text:
        r.warn("empty bibliography", "output/main.log")
    todos = sum(read(f).count("\\todo{") for f in sorted((ROOT / "chapters").glob("*.tex")))
    if todos:
        (r.fail if final else r.warn)(f"{todos} \\todo placeholder(s) in chapters")
    return r


# ------------------------------------------------------------------ qa-infra
def frontmatter(p):
    m = re.match(r"---\s*\n(.*?)\n---", read(p), re.S)
    return dict(re.findall(r"^(\w[\w-]*):\s*(.+)$", m.group(1), re.M)) if m else {}


def check_infra(final):
    r = Report("qa-infra")
    for n in ("README.md", "PRD.md", "PLAN.md", "TODO.md", "CLAUDE.md", "main.tex", "diamonds.cls",
              "references/references.bib", "scripts/build.ps1", "docs/reproducibility.md"):
        if not (ROOT / n).is_file():
            r.fail("required file missing", n)
    nums = sorted(int(p.name[:2]) for p in (ROOT / "prompts").glob("[0-9][0-9]-*.md"))
    if nums != list(range(1, len(nums) + 1)):
        r.fail(f"prompt numbering not contiguous: {nums}", "prompts/")
    for s in REQUIRED_SKILLS:
        p = ROOT / ".claude" / "skills" / s / "SKILL.md"
        if not p.is_file():
            r.fail("required QA skill missing", rel(p) if p.parent.exists() else f".claude/skills/{s}/SKILL.md")
            continue
        fm = frontmatter(p)
        if fm.get("name") != s or not fm.get("description"):
            r.fail("SKILL.md frontmatter needs name (= folder) and description", rel(p))
    for a in REQUIRED_AGENTS:
        if not (ROOT / ".claude" / "agents" / f"{a}.md").is_file():
            r.fail("agent definition missing", f".claude/agents/{a}.md")
    build = read(ROOT / "scripts" / "build.ps1") if (ROOT / "scripts" / "build.ps1").is_file() else ""
    if "lualatex" not in build or re.search(r"\bxelatex\b", build):
        r.fail("build script does not use LuaLaTeX exclusively", "scripts/build.ps1")
    cls = strip_comments(read(ROOT / "diamonds.cls"))
    if not re.search(r"style=ieee", cls):
        r.fail("biblatex style is not ieee", "diamonds.cls")
    tracked = tracked_files()
    if tracked is not None:
        deps = set()
        for f in tex_sources():
            tex = strip_comments(read(f))
            deps |= {m if m.endswith(".tex") else m + ".tex"
                     for m in re.findall(r"\\(?:include|input)\{([^}]+)\}", tex)}
            deps |= set(re.findall(r"\\addbibresource\{([^}]+)\}", tex))
            for m in re.findall(r"\\(?:includegraphics(?:\[[^\]]*\])?|ivoryfigure(?:\[[^\]]*\])?)\{([^}]+)\}", tex):
                img = find_image(m)
                if img:
                    deps.add(rel(img))
        # Graph generators and their data are build inputs too (docs/reproducibility.md, RT-12)
        deps |= {rel(p) for p in (ROOT / "scripts" / "graphs").glob("*.py")}
        deps |= {rel(p) for p in (ROOT / "data").rglob("*") if p.is_file()}
        for d in sorted(deps):
            if d not in tracked:
                r.fail("build input not tracked by Git (breaks clean-clone reproducibility)", d)
    # RT-01: Lua code in sources would run with file-system access during automatic builds
    for f in tex_sources():
        for n, line in enumerate(strip_comments(read(f)).splitlines(), 1):
            if LUA_CODE.search(line):
                r.fail("Lua code in a TeX source (needs explicit human review; the guard blocks builds)",
                       f"{rel(f)}:{n}")
    if not any(i["status"] == "FAIL" for i in r.items):
        r.ok("required files, prompts, skills, agents, LuaLaTeX build, IEEE style, tracked inputs")
    return r


# ------------------------------------------------------------------ qa-cls-version
def check_cls_version(final):
    r = Report("qa-cls-version")
    cls = read(ROOT / "diamonds.cls")
    pc = re.search(r"\\ProvidesClass\{diamonds\}\[(\d{4}/\d{2}/\d{2}) v([\d.]+)", cls)
    mv = re.search(r"\\def\\DiamondsClassVersion\{([\d.]+)\}", cls)
    md = re.search(r"\\def\\DiamondsClassDate\{([\d/]+)\}", cls)
    if not (pc and mv and md):
        r.fail("version metadata missing (\\ProvidesClass, \\DiamondsClassVersion, \\DiamondsClassDate)", "diamonds.cls")
        return r
    date, ver = pc.group(1), pc.group(2)
    if (mv.group(1), md.group(1)) != (ver, date):
        r.fail(f"\\ProvidesClass says v{ver} {date} but macros say v{mv.group(1)} {md.group(1)}", "diamonds.cls")
    cl = ROOT / "docs" / "cls-changelog.md"
    top = re.search(r"^## v([\d.]+) \(([\d/]+)\)", read(cl), re.M) if cl.is_file() else None
    if not top:
        r.fail("no version entry in docs/cls-changelog.md", "docs/cls-changelog.md")
    elif (top.group(1), top.group(2)) != (ver, date):
        r.fail(f"changelog top entry v{top.group(1)} {top.group(2)} != class v{ver} {date}", "docs/cls-changelog.md")
    # RT-07: a changed class with the same version as the last commit is an unversioned change
    try:
        head = subprocess.run(["git", "show", "HEAD:diamonds.cls"], cwd=ROOT, capture_output=True,
                              text=True, check=True).stdout
        hv = re.search(r"\\ProvidesClass\{diamonds\}\[\d{4}/\d{2}/\d{2} v([\d.]+)", head)
        if hv and head.replace("\r\n", "\n") != cls.replace("\r\n", "\n") and hv.group(1) == ver:
            r.fail(f"diamonds.cls changed since HEAD but is still v{ver}; bump the version", "diamonds.cls")
    except (OSError, subprocess.CalledProcessError):
        r.warn("could not compare with the committed class (no Git history?)", "diamonds.cls")
    log = ROOT / "output" / "main.log"
    if log.is_file() and f"Ivory Elegance v{ver}" not in read(log):
        r.warn("last build log was produced by a different class version; rebuild", "output/main.log")
    if not any(i["status"] == "FAIL" for i in r.items):
        r.ok(f"class v{ver} ({date}) consistent with changelog")
    return r


CHECKS = {"bidi": check_bidi, "table": check_table, "code": check_code, "img": check_img,
          "typeset": check_typeset, "infra": check_infra, "cls-version": check_cls_version}


def print_report(reports):
    for rep in reports:
        for i in rep.items:
            where = f"  [{i['where']}]" if i["where"] else ""
            print(f"{i['status']:4}  {i['check']:15} {i['message']}{where}")


def main(argv):
    final = "--final" in argv
    args = [a for a in argv if a != "--final"]
    if len(args) != 1 or (args[0] not in CHECKS and args[0] != "super"):
        print(__doc__)
        return 2
    names = list(CHECKS) if args[0] == "super" else [args[0]]
    reports = [CHECKS[n](final) for n in names]
    print_report(reports)
    items = [i for rep in reports for i in rep.items]
    fails = sum(i["status"] == "FAIL" for i in items)
    warns = sum(i["status"] == "WARN" for i in items)
    print(f"\n{args[0]}: {fails} FAIL, {warns} WARN")
    if args[0] == "super":
        QA_OUT.mkdir(parents=True, exist_ok=True)
        (QA_OUT / "qa-report.json").write_text(json.dumps(items, indent=2), encoding="utf-8")
        lines = ["# qa-super report", "", "| Status | Check | Message | Where |", "|---|---|---|---|"]
        lines += [f"| {i['status']} | {i['check']} | {i['message']} | {i['where']} |" for i in items]
        (QA_OUT / "qa-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
