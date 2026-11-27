# apply.ps1: install the phase-04 proposals (run by a HUMAN, from the repository root, in a normal terminal):
#     powershell -NoProfile -ExecutionPolicy Bypass -File proposals\phase04\apply.ps1
# Review first:  proposals\phase04\README.md. Afterwards: `git diff` / `git status`, then commit with safe-commit.
# Safe by design: new files are never overwritten. Replaced files are tracked by Git (restore with git restore).
# Patches are anchored and fail loudly if the anchor text isn't found exactly once.
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$p = $PSScriptRoot
Set-Location $root
if (-not (Test-Path '.git') -or -not (Test-Path 'diamonds.cls')) { throw 'Run this from the Diamonds Reimagined repository.' }

# ---------- What this script changes (declared first so everything is checked before any write: RT-03) ----------
$newFiles = [ordered]@{
    "$p\scripts\qa\qa.py"             = 'scripts\qa\qa.py'
    "$p\tests\fixtures\ieee-smoke.tex" = 'tests\fixtures\ieee-smoke.tex'
    "$p\tests\fixtures\ieee-smoke.bib" = 'tests\fixtures\ieee-smoke.bib'
    "$p\tests\test_qa.py"             = 'tests\test_qa.py'
}
foreach ($s in 'qa-super','qa-bidi','qa-table','qa-code','qa-img','qa-typeset','qa-infra','qa-cls-version') {
    $newFiles["$p\claude-skills\$s\SKILL.md"] = ".claude\skills\$s\SKILL.md"
}
$replaceFiles = [ordered]@{
    "$p\scripts\build.ps1"                  = 'scripts\build.ps1'
    "$p\CLAUDE.md"                          = 'CLAUDE.md'
    "$p\claude-skills\build-report\SKILL.md" = '.claude\skills\build-report\SKILL.md'
}
# Anchored text patches: patches\<name>.old.txt must occur exactly once and is replaced by <name>.new.txt
$patches = @(
    @('scripts\hooks\guard.py', 'guard-1'),     # read-only agents may run the smoke build
    @('scripts\hooks\guard.py', 'guard-2'),     # read-only agents may run the 8 qa.py subcommands
    @('scripts\hooks\guard.py', 'guard-3'),     # RT-01: Lua-code detector
    @('scripts\hooks\guard.py', 'guard-4'),     # RT-01: refuse builds with Lua code; A7 duplicate audit line
    @('.claude\settings.json',  'settings-1'),  # exact allow rules (PowerShell + Bash forms: RT-06)
    @('.claude\settings.json',  'settings-2')   # protect scripts/qa/**
)
function Read-Patch($name, $kind) { [IO.File]::ReadAllText("$p\patches\$name.$kind.txt") -replace "`r`n", "`n" }

# ---------- Preflight: nothing is written unless every check passes ----------
$problems = @()
if (git status --porcelain -- proposals/phase04) {
    $problems += 'proposals/phase04 has uncommitted changes. Commit the reviewed version first, so what runs is what was reviewed (RT-05).' }
foreach ($kv in $newFiles.GetEnumerator()) {
    if (-not (Test-Path -LiteralPath $kv.Key)) { $problems += "missing proposal file: $($kv.Key)" }
    if (Test-Path -LiteralPath $kv.Value)     { $problems += "target already exists (never overwritten): $($kv.Value)" }
}
foreach ($kv in $replaceFiles.GetEnumerator()) {
    if (-not (git ls-files -- $kv.Value)) { $problems += "replace target is not tracked (no Git backup): $($kv.Value)" }
    else {
        git diff --quiet HEAD -- $kv.Value
        if ($LASTEXITCODE -ne 0) { $problems += "replace target has uncommitted edits that would be lost: $($kv.Value) (RT-04)" }
    }
}
$texts = @{}
foreach ($pt in $patches) {
    $file = $pt[0]
    if (-not $texts.ContainsKey($file)) { $texts[$file] = [IO.File]::ReadAllText((Join-Path $root $file)) -replace "`r`n", "`n" }
    $old = Read-Patch $pt[1] 'old'
    $n = ([regex]::Matches($texts[$file], [regex]::Escape($old))).Count
    if ($n -ne 1) { $problems += "patch anchor '$($pt[1])' found $n times in $file (expected 1)" }
    else { $texts[$file] = $texts[$file].Replace($old, (Read-Patch $pt[1] 'new')) }
}
try { $null = $texts['.claude\settings.json'] | ConvertFrom-Json } catch { $problems += 'patched .claude\settings.json would not be valid JSON' }
if ($problems) {
    Write-Host 'PREFLIGHT FAILED - nothing was changed:' -ForegroundColor Red
    $problems | ForEach-Object { Write-Host "  - $_" }
    exit 1
}
Write-Host 'Preflight OK - applying' -ForegroundColor Green

# ---------- Apply ----------
foreach ($kv in $newFiles.GetEnumerator()) {
    New-Item -ItemType Directory -Force (Split-Path $kv.Value) | Out-Null
    Copy-Item -LiteralPath $kv.Key -Destination $kv.Value
    Write-Host "  + $($kv.Value)"
}
foreach ($kv in $replaceFiles.GetEnumerator()) {
    Copy-Item -LiteralPath $kv.Key -Destination $kv.Value -Force
    Write-Host "  ~ $($kv.Value) (original in Git)"
}
foreach ($file in $texts.Keys) {
    [IO.File]::WriteAllText((Join-Path $root $file), $texts[$file])
    Write-Host "  * $file patched"
}

# ---------- Verification: each step in its own process, so exit codes are real and every step runs (RT-03) ----------
$ErrorActionPreference = 'Continue'
$steps = @(
    @('build',      'powershell', @('-NoProfile', '-File', 'scripts\build.ps1')),
    @('smoke-test', 'powershell', @('-NoProfile', '-File', 'scripts\build.ps1', '-SmokeTest')),
    @('unittest',   'py',         @('-B', '-m', 'unittest', 'discover', '-s', 'tests')),
    @('qa-super',   'py',         @('-B', 'scripts\qa\qa.py', 'super'))
)
$results = foreach ($s in $steps) {
    Write-Host "==> $($s[0])" -ForegroundColor DarkYellow
    & $s[1] $s[2]
    [pscustomobject]@{ Step = $s[0]; ExitCode = $LASTEXITCODE }
}
$results | Format-Table -AutoSize | Out-String | Write-Host
Write-Host "Done. Review 'git diff' and 'git status' (qa-super report: output\qa\qa-report.md)."
Write-Host "Then restart Claude Code (so settings and skills reload) and ask it to record these results and commit with safe-commit."
