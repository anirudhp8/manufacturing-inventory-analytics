# Local setup

Use Python 3.11 from the repository root in Windows PowerShell. Setup installs dependencies into .venv and creates output when absent.

```powershell
.\setup.ps1
.\run_tests.ps1
.\run_dashboard.ps1
```

Open http://127.0.0.1:8502 and stop with Ctrl+C. To refresh the generated database, CSV files and report run .\run_pipeline.ps1 with report.xlsx closed. Keep personal files outside output. Do not start overlapping refreshes.

Run .\.venv\Scripts\python.exe forecast.py to score the last six months. The previous-month baseline had MAE 17.52 and RMSE 22.07. Trailing three-month mean achieved 14.92 and 18.31. Exponential smoothing at 0.35 achieved 14.73 and 17.57. Predict each month before incorporating its realized demand.

## Optional SQL Server validation

Use Windows Authentication in SSMS on a development instance. Run sqlserver.sql only if its dedicated demo database does not already exist. Stop on any create error. Import output CSVs with UTF-8 and header-based mapping following table creation order. Map empty foreign keys to NULL. Verify SELECT COUNT(*) FROM dbo.overview against the main export and execute analytics_sqlserver.sql. Run `EXEC dbo.ReviewPeriod @start='20250101', @stop='20250201'` and compare to January 2025. End dates are exclusive.
