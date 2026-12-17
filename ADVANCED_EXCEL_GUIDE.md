# Excel review

Open output/report.xlsx. Executive Summary counts rows with COUNTA and includes a review dropdown, SUMIFS, COUNTIFS and INDEX/MATCH with IFERROR. Compare their cached values after recalculation. Convert the first detail range into a table named Detail. Insert a PivotTable on a new sheet. Set Rows to warehouse, Values to Sum of value and add a slicer for abc. Double-click a total to audit underlying records.

For a full CSV import named Facts, enter a row_id in B2 then use `=XLOOKUP(B2,Facts[row_id],Facts[date],"Missing")` in Excel 365 or 2021+. Earlier versions can use `=IFERROR(INDEX(Facts[date],MATCH(B2,Facts[row_id],0)),"Missing")`. Convert dates to Excel dates and use `=EOMONTH(C2,0)` for monthly grouping.

To schedule, create a Windows Task Scheduler basic task, choose a daily time outside refresh hours and select powershell.exe. Set arguments to `-NoProfile -File "FULL_PATH\generate_reports.ps1"` and Start in to the repository folder. Replace FULL_PATH with its absolute path. Disable overlapping launches. No task has been installed.