$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
    function Invoke-ProjectPython {
        & $python @args
        if ($LASTEXITCODE) { throw "Python exited with $LASTEXITCODE" }
    }
    Invoke-ProjectPython -m streamlit run app.py
} finally { Pop-Location }
