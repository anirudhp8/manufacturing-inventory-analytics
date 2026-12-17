$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
    function Invoke-ProjectPython {
        & $python @args
        if ($LASTEXITCODE) { throw "Python exited with $LASTEXITCODE" }
    }
    if (Test-Path output/analysis.db) { Write-Host 'Demo already exists. Use run_pipeline.ps1 to refresh.' } else { Invoke-ProjectPython pipeline.py }
} finally { Pop-Location }
