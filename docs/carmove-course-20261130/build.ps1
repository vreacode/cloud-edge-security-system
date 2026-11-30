$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Get-Command perl -ErrorAction SilentlyContinue)) {
  foreach ($perlDirectory in @('C:\Program Files\Git\usr\bin', 'D:\msys64\usr\bin')) {
    if (Test-Path (Join-Path $perlDirectory 'perl.exe')) {
      $env:PATH = "$perlDirectory;" + $env:PATH
      break
    }
  }
}
& latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
if ($LASTEXITCODE -ne 0) { throw 'Report build failed.' }
$log = Get-Content -LiteralPath 'build/main.log' -Raw
if ($log -match 'Overfull|Underfull|Missing character|LaTeX Warning:|multiply defined') { throw 'Review report layout or references before publishing.' }
Copy-Item -LiteralPath 'build/main.pdf' -Destination 'CarMove_Course_Report_Public.pdf' -Force
