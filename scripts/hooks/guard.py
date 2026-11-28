"""PreToolUse safety guard for Diamonds Reimagined (Claude Code hook).

Configured in .claude/settings.json (and as a backup in read-only agents' frontmatter):
    py -I -B scripts/hooks/guard.py shell      # Bash / PowerShell
    py -I -B scripts/hooks/guard.py file       # Write / Edit / NotebookEdit  ("write" is an alias)
    py -I -B scripts/hooks/guard.py readonly   # Bash / PowerShell, always read-only allowlist

Reads the hook JSON from stdin and prints a PreToolUse decision as JSON on stdout.
Prints nothing (exit 0) when it has no objection, so the normal permission rules decide.
Decisions are appended to output/guard-audit.log (git-ignored; token-like strings masked).
Standard library only. It never reads or prints credentials.

Role separation enforced here (agent_type from the hook input):
    detector, red-team      read-only: no file writes; shell limited to READONLY_ALLOW
    incident-investigator   file writes only inside incidents/; shell limited to READONLY_ALLOW
    fixer                   may edit files; may not stage, commit, push, pull, or merge
    main session            routine work; commits/pushes go through scripts/safe-*.ps1
"""
import json
import os
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
AUDIT_LOG = PROJECT / "output" / "guard-audit.log"

READONLY_AGENTS = {"detector", "red-team"}
INVESTIGATOR = "incident-investigator"
FIXER = "fixer"

# ---------------------------------------------------------------- deny anywhere in a command
DESTRUCTIVE = [
    # deletion
    (r"\b(Remove-Item|Remove-ItemProperty|Clear-Content|Clear-Item|Clear-RecycleBin|Format-Volume|Remove-Partition)\b", "deletion cmdlet"),
    (r"(^|[\s;|&(])(rm|rmdir|del|erase|rd|ri|rni|shred|unlink)(\s|$)", "deletion command"),
    (r"(\.|::)(Delete|DeleteSubKeyTree)\s*\(|\bos\.(remove|unlink|rmdir)\b|\bshutil\.rmtree\b", "programmatic deletion"),
    # destructive / history-rewriting git
    (r"\bgit\s+clean\b", "git clean"),
    (r"\bgit\s+reset\s+(.*\s)?--hard\b", "git reset --hard"),
    (r"\bgit\s+push\b.*(\s--force\b|\s--force-with-lease\b|\s--force-if-includes\b|\s-f\b|\s\+\S)", "force push"),
    (r"\bgit\s+push\b.*(\s--delete\b|\s-d\b|\s--mirror\b|\s--prune\b|\s:\S)", "remote ref deletion / mirror push"),
    (r"\bgit\s+branch\b.*(\s-D\b|\s--delete\s+--force\b|\s--force\s+--delete\b|\s-df\b|\s-fd\b)", "forced branch deletion"),
    (r"\bgit\s+(filter-branch|filter-repo|replace)\b|\bgit\s+update-ref\s+(-d|--delete)\b"
     r"|\bgit\s+reflog\s+(expire|delete)\b|\bgit\s+gc\b.*--prune", "history rewriting / object deletion"),
    # forged identity
    (r"\bgit\b.*\s--author[=\s]|\bgit\s+-c\s+user\.|\bGIT_(AUTHOR|COMMITTER)_(NAME|EMAIL|DATE)\b", "Git identity override"),
    # repository administration
    (r"\bgh\s+repo\s+(delete|edit|archive|rename|unarchive)\b|--visibility\b|\bgh\s+api\b.*(collaborators|visibility|-X\s*DELETE|--method\s+DELETE)", "repository visibility/collaborator/admin change"),
    # permission bypass
    (r"--dangerously-skip-permissions|bypassPermissions", "permission bypass"),
    # unrelated personal / credential files, and Assignment 01
    (r"(?i)[\\/]\.ssh\b|\.git-credentials|GitHub CLI[\\/]hosts\.yml|[\\/]\.config[\\/]gh\b|\.credentials\.json|Microsoft[\\/]Credentials", "personal credential store"),
    (r"(?i)assignment[\s_-]*0?1(?!\d)", "Assignment 01 is out of scope"),
]

# ---------------------------------------------------------------- ask (main session)
ASK = [
    (r"\bgit\b.*(--output|--no-index|--ext-diff)", "this git option writes a file or reads outside the project"),
    (r"\bgit\s+commit\b.*(--amend|--no-verify|-n\b)", "amending or skipping hooks rewrites/bypasses history checks"),
    (r"\bgit\s+(rebase|cherry-pick|revert)\b", "history-changing git operation"),
    (r"\bgit\s+branch\b.*(\s-d\b|\s--delete\b|\s-m\b|\s-M\b)", "branch deletion/rename"),
]

# ---------------------------------------------------------------- read-only shell allowlist
READONLY_ALLOW = [
    r"(\.[\\/])?scripts[\\/]build\.ps1( -SmokeTest)?",
    r"(powershell|pwsh)(\.exe)? (-NoProfile )?(-ExecutionPolicy Bypass )?-File \"?(\.[\\/])?scripts[\\/]build\.ps1\"?",
    r"py( -B)? -m unittest discover -s tests( -v)?",
    r"py( -B)? scripts[\\/]check_repo\.py --(all|staged)",
    r"py -B scripts[\\/]qa[\\/]qa\.py (super|bidi|table|code|img|typeset|infra|cls-version)( --final)?",
    r"git (status|log|diff|show|ls-files|rev-parse|check-ignore|blame|shortlog|rev-list|merge-base)( [^;&|<>`$(){}\r\n]*)?",
    r"git branch( --list| -a| -v| -vv)*",
    r"git remote -v",
]
READONLY_FORBIDDEN_ARGS = re.compile(r"--output|--ext-diff|--no-index|\s-c\s|--exec")

# Fixer may not perform version-control state changes (orchestrator only).
FIXER_FORBIDDEN = re.compile(r"\bgit\s+(add|commit|push|pull|fetch|merge|checkout|switch|restore|stash|tag|remote)\b"
                             r"|safe-(commit|push)\.ps1", re.IGNORECASE)

# Graph scripts are auto-run only if they pass this static screen.
GRAPH_CMD = re.compile(r"py( -B)? scripts[\\/]graphs[\\/]([\w.-]+\.py)", re.IGNORECASE)
GRAPH_BANNED = re.compile(r"\b(subprocess|socket|urllib|requests|http\.client|ftplib|smtplib|ctypes|winreg|shutil"
                          r"|os\.(system|popen|remove|unlink|rmdir|removedirs|exec\w*|spawn\w*|startfile|chmod)"
                          r"|eval|exec|compile|__import__|importlib|pickle|marshal)\b|\.unlink\(|\.rmdir\(")

TOKEN_MASK = re.compile(r"(gh[pousr]_|github_pat_|sk-)[A-Za-z0-9_-]+")
_ctx = {}


def audit(decision):
    """Append one line per decision. Never fails the hook; masks token-like strings."""
    if os.environ.get("GUARD_NO_AUDIT") == "1":   # set by tests/test_guard.py
        return
    try:
        from datetime import datetime
        cmd = TOKEN_MASK.sub(r"\1***", (_ctx.get("cmd") or "").replace("\n", " "))[:200]
        line = "\t".join([datetime.now().isoformat(timespec="seconds"), _ctx.get("tool", ""),
                          _ctx.get("agent") or "main", _ctx.get("mode", ""), decision, cmd])
        with open(AUDIT_LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except (OSError, UnicodeError):
        pass


def decide(decision, reason):
    audit(decision)
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": f"[guard] {reason}",
    }}))
    sys.exit(0)


def project_cd_prefix():
    """Regex for an optional 'cd <project> && ' prefix, in Windows or Git Bash spelling."""
    win = str(PROJECT)
    posix = "/" + win[0].lower() + win[2:].replace("\\", "/")
    alts = "|".join(re.escape(p) for p in {win, win.replace("\\", "/"), posix})
    return rf"(cd \"?({alts})\"? && )?"


def strip_commit_message(cmd):
    """For commit commands only, blank out literal message text so words like 'rm' in a message
    don't trigger the deletion rules. Double-quoted text containing $ or ` (which a shell may
    expand or execute) is kept, so it is still scanned."""
    if not re.match(r"\s*(git\s+commit|(\.[\\/])?scripts[\\/]safe-commit\.ps1)\b", cmd, re.IGNORECASE):
        return cmd
    cmd = re.sub(r"'[^']*'", "''", cmd)
    return re.sub(r'"[^"$`]*"', '""', cmd)


def readonly_check(cmd, who):
    stripped = cmd.strip()
    prefix = project_cd_prefix()
    if any(re.fullmatch(prefix + p, stripped, re.IGNORECASE) for p in READONLY_ALLOW) \
            and not READONLY_FORBIDDEN_ARGS.search(stripped):
        audit("allow-readonly")
        return
    decide("deny", f"{who} may run only the build (without -Clean), the unittest suite, the integrity check, "
                   "or read-only git commands. Use Read/Grep/Glob for everything else.")


def resolve(path, data):
    p = Path(path)
    if not p.is_absolute():
        p = Path(data.get("cwd") or os.getcwd()) / p
    try:
        return p.resolve()
    except OSError:
        return p


def inside(p, base):
    try:
        p.relative_to(base)
        return True
    except ValueError:
        return False


def file_policy(data, tool_input, agent):
    tool = data.get("tool_name", "")
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not path:
        return
    p = resolve(path, data)
    if re.search(r"(?i)assignment[\s_-]*0?1(?!\d)", str(p)):
        decide("deny", "Assignment 01 is out of scope for this project.")
    if agent in READONLY_AGENTS:
        decide("deny", f"{agent} is read-only and may not create or modify files.")
    if agent == INVESTIGATOR and not inside(p, PROJECT / "incidents"):
        decide("deny", "incident-investigator may write only inside incidents/.")
    if tool == "Write" and p.exists():
        decide("ask", f"Write would replace the whole existing file {p.name}. Approve the overwrite?")
    audit("no-objection")


def graph_script_check(cmd):
    m = GRAPH_CMD.fullmatch(cmd.strip())
    if not m:
        return
    script = PROJECT / "scripts" / "graphs" / m.group(2)
    try:
        src = script.read_text(encoding="utf-8")
    except OSError:
        return
    hits = sorted(set(x.group(0) for x in GRAPH_BANNED.finditer(src)))
    if hits:
        decide("ask", f"graph script uses non-plotting capabilities ({', '.join(hits[:6])}); review before running.")
    audit("allow-graph")


# RT-01 (phase 04): under LuaLaTeX, \directlua & co. run Lua with file-system access during a build.
# Builds are automatic, so the guard refuses to start one while the TeX sources contain Lua code.
LUA_CODE = re.compile(r"\\(directlua|latelua|luaexec|luadirect|luacode)\b|\\begin\{luacode\*?\}")


def lua_in_sources():
    files = [PROJECT / "main.tex", PROJECT / "diamonds.cls"] + sorted((PROJECT / "chapters").glob("*.tex")) \
        + sorted((PROJECT / "tests" / "fixtures").glob("*.tex"))
    for f in files:
        try:
            text = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8", errors="ignore"))
        except OSError:
            continue
        if LUA_CODE.search(text):
            return f.name
    return None


def shell_policy(cmd, agent, mode):
    scan = strip_commit_message(cmd)
    for pattern, label in DESTRUCTIVE:
        # Case-insensitive except where Git distinguishes flags by case (branch -D vs -d).
        flags = 0 if label == "forced branch deletion" else re.IGNORECASE
        if re.search(pattern, scan, flags):
            decide("deny", f"blocked ({label}). A human must do this manually if it is really needed.")

    # safe-commit / safe-push run the build internally, out of the guard's sight, so they are covered too
    lua_file = lua_in_sources() if re.search(r"build\.ps1|safe-(commit|push)\.ps1", cmd, re.IGNORECASE) else None
    if lua_file:
        decide("deny", f"{lua_file} contains Lua code (\\directlua/luacode); a human must review it before any build.")
    if mode == "readonly" or agent in READONLY_AGENTS:
        readonly_check(cmd, agent or "this read-only agent")
        return
    if agent == INVESTIGATOR:
        readonly_check(cmd, "incident-investigator")
        return
    if agent == FIXER and FIXER_FORBIDDEN.search(cmd):
        decide("deny", "fixer may change files but not version-control state; the orchestrator commits via safe-commit.")

    for pattern, reason in ASK:
        if re.search(pattern, scan):
            decide("ask", reason)
    graph_script_check(cmd)
    audit("no-objection")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "shell"
    if mode == "write":
        mode = "file"
    data = json.load(sys.stdin)
    tool_input = data.get("tool_input") or {}
    agent = (data.get("agent_type") or "").strip().lower()
    _ctx.update(mode=mode, tool=data.get("tool_name", ""), agent=agent,
                cmd=tool_input.get("command") or tool_input.get("file_path") or tool_input.get("notebook_path") or "")

    if mode == "file":
        file_policy(data, tool_input, agent)
    else:
        shell_policy(tool_input.get("command") or "", agent, mode)


if __name__ == "__main__":
    main()
