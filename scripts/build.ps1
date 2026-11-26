# build.ps1: compile the report with XeLaTeX + Biber into output/
# Usage:  .\scripts\build.ps1 [-Clean]
# latexmk is not used because it needs Perl (not installed). See docs/environment-check.md.
param([switch]$Clean)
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
    # \include writes one .aux per chapter, so the subfolder must exist
    New-Item -ItemType Directory -Force "$out/chapters" | Out-Null

    $tex = @('-interaction=nonstopmode', '-halt-on-error', '-file-line-error', "-output-directory=$out", 'main.tex')
    function Invoke-Step($name, $exe, $argList) {
        Write-Host "==> $name" -ForegroundColor DarkYellow
        & $exe @argList | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "$name failed (exit $LASTEXITCODE). See $out/main.log or $out/main.blg." }
    }
    Invoke-Step 'xelatex (1/3)' xelatex $tex
    Invoke-Step 'biber'         biber   @("--input-directory=$out", "--output-directory=$out", 'main')
    Invoke-Step 'xelatex (2/3)' xelatex $tex
    Invoke-Step 'xelatex (3/3)' xelatex $tex

    $warn = Select-String -Path "$out/main.log" -Pattern 'LaTeX Warning|Package \w+ Warning' | Measure-Object
    Write-Host "Built $out/main.pdf ($($warn.Count) warnings in log)" -ForegroundColor Green
}
finally { Pop-Location }
