$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
    function Invoke-ProjectPython {
        & $python @args
        if ($LASTEXITCODE) { throw "Python exited with $LASTEXITCODE" }
    }
    if (!(Test-Path $python)) {
        if (Get-Command py -ErrorAction SilentlyContinue) { py -3.11 -m venv .venv }
        elseif (Get-Command python -ErrorAction SilentlyContinue) { python -m venv .venv }
        else { throw "Python 3.11 required" }
        if ($LASTEXITCODE) { throw "Environment setup failed" }
    }
    Invoke-ProjectPython -m pip install -r requirements.txt
    Invoke-ProjectPython -m json.tool config.json
    if (!(Test-Path output/analysis.db)) { Invoke-ProjectPython pipeline.py }
    Write-Host 'Next run .\run_tests.ps1 and .\run_dashboard.ps1'
} finally { Pop-Location }
