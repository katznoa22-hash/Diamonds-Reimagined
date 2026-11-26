# safe-push.ps1: the only automatically allowed way to push.
# Pushes the current branch to the APPROVED remote only, fast-forward only, after all checks pass.
# The approved remote is defined by a human in .claude/approved-remote.json:
#   { "remote": "origin", "url": "https://github.com/<owner>/<repo>.git", "branches": ["main"] }
# Exit codes: 0 pushed, 1 refused (check failed), 3 no approved remote yet (stay local).
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
function Stop-Push($msg, $code = 1) { Write-Host "safe-push: REFUSED - $msg" -ForegroundColor Red; exit $code }
function Get-NormalUrl($u) { ($u.Trim() -replace '\.git$', '' -replace '/$', '').ToLowerInvariant() }
try {
    # 1. Approved destination
    $cfgPath = Join-Path $root '.claude\approved-remote.json'
    if (-not (Test-Path $cfgPath)) { Stop-Push 'no approved remote is configured (.claude/approved-remote.json). Working locally.' 3 }
    $cfg = Get-Content $cfgPath -Raw | ConvertFrom-Json
    if (-not $cfg.remote -or -not $cfg.url -or -not $cfg.branches) { Stop-Push 'approved-remote.json is incomplete.' }
    $actual = git remote get-url $cfg.remote 2>$null
    if ($LASTEXITCODE -ne 0) { Stop-Push "remote '$($cfg.remote)' does not exist." }
    if ((Get-NormalUrl $actual) -ne (Get-NormalUrl $cfg.url)) { Stop-Push "remote '$($cfg.remote)' is $actual, not the approved $($cfg.url)." }
    $pushUrl = git remote get-url --push $cfg.remote
    if ((Get-NormalUrl $pushUrl) -ne (Get-NormalUrl $cfg.url)) { Stop-Push "push URL $pushUrl differs from the approved URL." }

    # 2. Branch and working tree
    $branch = git symbolic-ref --short -q HEAD
    if (-not $branch) { Stop-Push 'detached HEAD.' }
    if ($cfg.branches -notcontains $branch) { Stop-Push "branch '$branch' is not in the approved list ($($cfg.branches -join ', '))." }
    if (git status --porcelain --untracked-files=no) { Stop-Push 'uncommitted changes in tracked files - commit them with safe-commit first.' }
    if (git diff --name-only --diff-filter=U) { Stop-Push 'unresolved merge conflicts - human review required.' }

    # 3. Preserve teammates' work: remote must be an ancestor (fast-forward only)
    Write-Host "==> fetching $($cfg.remote)" -ForegroundColor DarkYellow
    git fetch --quiet $cfg.remote; if ($LASTEXITCODE -ne 0) { Stop-Push 'git fetch failed.' }
    $remoteRef = "refs/remotes/$($cfg.remote)/$branch"
    git show-ref --verify --quiet $remoteRef
    $remoteExists = ($LASTEXITCODE -eq 0)
    if ($remoteExists) {
        git merge-base --is-ancestor $remoteRef HEAD
        if ($LASTEXITCODE -ne 0) { Stop-Push "the remote has commits you do not have. Run 'git pull --ff-only'; if it fails, the branches diverged and a human must merge (preserve both contributors' work)." }
        $range = "$remoteRef..HEAD"
    } else { $range = 'HEAD' }
    $outgoing = @(git rev-list $range)
    if ($outgoing.Count -eq 0) { Write-Host 'safe-push: nothing to push.' -ForegroundColor Green; exit 0 }

    # 4. Identity: outgoing commits must be authored by the configured contributor (no fabricated authorship)
    $email = (git config user.email).ToLowerInvariant()
    $foreign = git log --format='%h %ae' $range | Where-Object { ($_ -split ' ')[1].ToLowerInvariant() -ne $email }
    if ($foreign) { Stop-Push "outgoing commits not authored by the current contributor: $($foreign.Count). Human review required." }

    # 5. Integrity and quality checks
    Write-Host '==> integrity check (outgoing changes and all tracked files)' -ForegroundColor DarkYellow
    if ($remoteExists) { py -B scripts/check_repo.py --range $range; if ($LASTEXITCODE -ne 0) { Stop-Push 'integrity check failed (outgoing).' } }
    py -B scripts/check_repo.py --all; if ($LASTEXITCODE -ne 0) { Stop-Push 'integrity check failed (tracked files).' }
    Write-Host '==> unit tests' -ForegroundColor DarkYellow
    py -B -m unittest discover -s tests 2>&1 | Select-Object -Last 3 | Write-Host
    if ($LASTEXITCODE -ne 0) { Stop-Push 'tests failed.' }
    Write-Host '==> LaTeX build' -ForegroundColor DarkYellow
    & "$root\scripts\build.ps1"; if (-not $?) { Stop-Push 'LaTeX build failed.' }

    # 6. Regular push: no force, no tags, no deletes, explicit refspec
    Write-Host "==> pushing $($outgoing.Count) commit(s) to $($cfg.remote)/$branch" -ForegroundColor DarkYellow
    git push --no-follow-tags $cfg.remote "HEAD:refs/heads/$branch"
    if ($LASTEXITCODE -ne 0) { Stop-Push 'git push failed (it was not forced; resolve and retry).' }
    Write-Host 'safe-push: done.' -ForegroundColor Green
}
finally { Pop-Location }
