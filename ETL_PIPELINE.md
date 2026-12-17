# From source to report

1. Read config.json and prepare Fixed-seed monthly stock and production simulation.
2. In model.py build typed DataFrames and apply the rules below.
3. In pipeline.py create keyed tables, insert dimensions before facts, index dates and export CSVs. Check referential integrity with test_schema.py.
4. Review output/report.xlsx and in a disposable clean offline clone, run assets.py to refresh documentation and sample extracts from the demo only.

Stock is valued at fixed unit standard cost in INR. Opening plus accepted receipts, returns and signed transfers less issues equals closing. Transfers pair identical SKUs at adjacent sites. Demand above available units sets the shortage flag. Usage is issue cost. Annualized turnover divides cumulative issues scaled by 12/months by the mean closing balance. DIO is 365/turnover. Coverage is 30 times closing divided by mean monthly demand. Undefined ratios stay blank.

Age measures days since last issue. Dead starts at the configured threshold, idle at 60 days and slow below 45 issues in the month. ABC uses running issue value ranked within each month with 80% and 95% cumulative cutoffs. XYZ uses demand standard deviation divided by its mean with boundaries 0.25 and 0.50. Zero demand falls into Z.

Safety stock rounds up z times monthly sigma times the square root of lead days/30. Reorder point adds expected lead demand. EOQ rounds up the square root of twice annual demand times ordering cost divided by annual unit holding cost. Reorder shows EOQ at or below the trigger. Excess is stock above reorder point plus one EOQ. Utilization divides closing units by slot capacity. Ratios on cards average individual rows.

Delivery score awards 70 points for arrival within 12 days plus 30 times accepted share. PPV is accepted quantity times price less standard rate. Production achievement is actual/planned. Yield is actual/material. Waste is input less output against a one-to-one standard. Cost includes material at standard and INR 12 conversion per good unit.

Run .\.venv\Scripts\python.exe forecast.py to score the last six months. The previous-month baseline had MAE 17.52 and RMSE 22.07. Trailing three-month mean achieved 14.92 and 18.31. Exponential smoothing at 0.35 achieved 14.73 and 17.57. Predict each month before incorporating its realized demand.