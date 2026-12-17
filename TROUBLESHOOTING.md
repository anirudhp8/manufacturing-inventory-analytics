# Troubleshooting

No dashboard data? Run pipeline.py with the local interpreter and confirm output/analysis.db has an overview view.

Blank selection? Reset filters and check the date span before narrowing categories.

Locked workbook? Close Excel and rerun generate_reports.ps1.

Wrong Python packages? Check .venv\Scripts\python.exe -m pip check and compare versions.txt.

Negative balance? Reconstruct signed changes in sequence order, checking paired transfers before investigating issues.