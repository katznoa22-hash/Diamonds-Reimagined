# safe-commit.ps1: the only automatically allowed way to create a local commit.
# Usage:
#   .\scripts\safe-commit.ps1 -Message 'Add CVD process diagram to technology chapter'
#   .\scripts\safe-commit.ps1 -MessageFile output\commit-msg.txt   # multi-line; the file is removed after the commit
# Commits ONLY what is already staged (git add ...). Never pushes.
param([string]$Message, [string]$MessageFile)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
function Stop-Commit($msg) { Write-Host "safe-commit: REFUSED - $msg" -ForegroundColor Red; exit 1 }
try {
    # 1. Message: exactly one source, meaningful subject line
    if ([bool]$Message -eq [bool]$MessageFile) { Stop-Commit 'give exactly one of -Message or -MessageFile.' }
    if ($MessageFile) {
        $full = [IO.Path]::GetFullPath((Join-Path $root $MessageFile))
        if (-not $full.StartsWith([IO.Path]::GetFullPath("$root\output\"), [StringComparison]::OrdinalIgnoreCase)) {
            Stop-Commit 'the message file must be inside output/.' }
        if (-not (Test-Path -LiteralPath $full -PathType Leaf)) { Stop-Commit "message file not found: $MessageFile" }
        $text = [IO.File]::ReadAllText($full)
    } else { $text = $Message }
    $subject = ($text -split "`r?`n")[0].Trim()
    if ($subject.Length -lt 12 -or $subject.Length -gt 100) { Stop-Commit 'the subject line must be 12-100 characters.' }
    if ($subject -match '^(?i)(wip|update|updates|fix|fixes|changes|misc|stuff|commit|test)\.?$') {
        Stop-Commit "subject '$subject' is not descriptive." }

    # 2. Identity: the real, configured contributor; no overrides
    foreach ($v in 'GIT_AUTHOR_NAME','GIT_AUTHOR_EMAIL','GIT_COMMITTER_NAME','GIT_COMMITTER_EMAIL') {
        if (Test-Path "env:$v") { Stop-Commit "environment variable $v overrides the Git identity." } }
    $name = git config user.name; $email = git config user.email
    if (-not $name -or -not $email) { Stop-Commit 'git user.name/user.email are not configured.' }

    # 3. Something must be staged; no merge in progress with conflicts
    $staged = git diff --cached --name-only
    if (-not $staged) { Stop-Commit 'nothing is staged.' }
    if (git diff --name-only --diff-filter=U) { Stop-Commit 'unresolved merge conflicts - human review required.' }

    # 4. Quality checks
    Write-Host '==> integrity check (staged files)' -ForegroundColor DarkYellow
    py -B scripts/check_repo.py --staged; if ($LASTEXITCODE -ne 0) { Stop-Commit 'integrity check failed.' }
    Write-Host '==> unit tests' -ForegroundColor DarkYellow
    py -B -m unittest discover -s tests 2>&1 | Select-Object -Last 3 | Write-Host
    if ($LASTEXITCODE -ne 0) { Stop-Commit 'tests failed.' }
    if ($staged | Where-Object { $_ -match '\.(tex|cls|bib)$' }) {
        Write-Host '==> LaTeX build (TeX sources staged)' -ForegroundColor DarkYellow
        & "$root\scripts\build.ps1"; if (-not $?) { Stop-Commit 'LaTeX build failed.' }
    }

    # 5. Commit with the configured identity (no --author, no --no-verify)
    $tmp = [IO.Path]::GetTempFileName()
    try {
        [IO.File]::WriteAllText($tmp, $text)
        git commit --quiet --cleanup=strip -F $tmp
        if ($LASTEXITCODE -ne 0) { Stop-Commit 'git commit failed.' }
    } finally { [IO.File]::Delete($tmp) }
    if ($MessageFile) { [IO.File]::Delete($full) }
    $info = git log -1 --format='%h %an <%ae> %s'
    Write-Host "safe-commit: created $info" -ForegroundColor Green
}
finally { Pop-Location }
