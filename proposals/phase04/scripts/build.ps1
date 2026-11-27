# build.ps1: compile the report with LuaLaTeX + Biber into output/ (official engine: LuaLaTeX, MiKTeX)
# Usage:  .\scripts\build.ps1              build main.tex -> output/main.pdf
#         .\scripts\build.ps1 -SmokeTest   build tests/fixtures/ieee-smoke.tex -> output/qa/smoke/ (class + IEEE regression)
#         .\scripts\build.ps1 -Clean       delete build files in output/ first (asks for approval)
# Exit codes: 0 = built and settled, 1 = compile error, 2 = built but NOT settled
# (undefined references or a rerun request remaining).
# latexmk is not used because it needs Perl (not installed). See docs/environment-check.md.
param([switch]$Clean, [switch]$SmokeTest)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
try {
    $out = 'output'
    if ($Clean -and (Test-Path $out)) {
        # Safety: delete only regular files that really live under <repo>\output.
        $outItem = Get-Item -LiteralPath $out -Force
        if ($outItem.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Refusing to clean: '$out' is a link/junction ($($outItem.Target))."
        }
        $outFull = [IO.Path]::GetFullPath((Join-Path $root $out)).TrimEnd('\') + '\'
        Get-ChildItem -LiteralPath $out -Recurse -File -Force |
            Where-Object { $_.Name -ne '.gitkeep' -and
                           -not ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) -and
                           $_.FullName.StartsWith($outFull, [StringComparison]::OrdinalIgnoreCase) } |
            Remove-Item -Force
    }

    if ($SmokeTest) { $src = 'tests/fixtures/ieee-smoke.tex'; $job = 'ieee-smoke'; $dir = "$out/qa/smoke" }
    else            { $src = 'main.tex';                      $job = 'main';       $dir = $out }
    # \include writes one .aux per chapter, so the subfolder must exist
    New-Item -ItemType Directory -Force "$dir/chapters" | Out-Null

    # -no-shell-escape: no \write18 (RT-01). Lua code in sources is blocked separately by the guard
    # before a build runs.
    $tex = @('-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error', '-file-line-error',
             "-output-directory=$dir", "-jobname=$job", $src)
    $log = "$dir/$job.log"
    function Invoke-Step($name, $exe, $argList) {
        Write-Host "==> $name" -ForegroundColor DarkYellow
        # RT-02: in Windows PowerShell 5.1, redirected native stderr becomes an ErrorRecord, which is
        # terminating under 'Stop'. Use 'Continue' locally and judge success by the exit code only.
        $ErrorActionPreference = 'Continue'
        $output = & $exe @argList 2>&1
        if ($LASTEXITCODE -ne 0) {
            $output | Select-Object -Last 25 | Write-Host
            throw "$name failed (exit $LASTEXITCODE). See $log or $dir/$job.blg."
        }
    }
    $unsettled = 'Please \(re\)run|Rerun to get|There were undefined references|Label\(s\) may have changed'

    Invoke-Step 'lualatex (1)' lualatex $tex
    Invoke-Step 'biber'        biber   @("--input-directory=$dir", "--output-directory=$dir", $job)
    $pass = 1
    do {
        $pass++
        Invoke-Step "lualatex ($pass)" lualatex $tex
        $again = Select-String -Path $log -Pattern $unsettled -Quiet
    } while ($again -and $pass -lt 5)

    $engine = (Get-Content $log -TotalCount 1)
    if ($engine -notmatch '^This is Lua(HB)?TeX') { throw "Unexpected engine in ${log}: $engine" }
    $warn = (Select-String -Path $log -Pattern '(LaTeX|Package \w+|Class \w+) Warning' | Measure-Object).Count
    $pages = if ((Get-Content $log -Raw) -match 'Output written on .*?\((\d+) pages?') { $Matches[1] } else { '?' }
    if ($again) {
        Write-Host "Built $dir/$job.pdf ($pages pages, $warn warnings) but NOT SETTLED after $pass passes: see $log" -ForegroundColor Red
        exit 2
    }
    Write-Host "Built $dir/$job.pdf with LuaLaTeX ($pages pages, $warn warnings in log, $pass passes)" -ForegroundColor Green
}
finally { Pop-Location }
