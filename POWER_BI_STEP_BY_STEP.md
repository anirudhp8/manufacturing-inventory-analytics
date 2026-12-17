# Power BI Desktop build and control totals

Use the CSV files in output after running pipeline.py. The sample directory contains only short extracts. These instructions and expressions have been checked against the exported schema. The [completed report](POWER_BI_GUIDE.md) has been validated in Desktop. The steps below describe manual reconstruction.

## Import and relationships

1. In Power Query choose Manage Parameters → New Parameter. Set Folder to the absolute path to output as Text, with no trailing slash. Disable automatic relationship detection.
2. Create a blank query for each block below. Copy the corresponding block of model.m into Advanced Editor, including let through in Typed. Give it the exact table name. Apply and check row counts.
3. Load theme.json from View → Themes. Mark DimDate as a date table on date. Use month (YYYY-MM) for period charts and date for time intelligence. Disable automatic date hierarchies.
4. Create active single-direction relationships exactly as listed. Each lookup filters the fact on the same named column. Leave all other tables disconnected.
5. Add each expression in measures.dax separately with New measure. Use whole numbers for counts, two decimals for currency and percentages for ratios. Hide row_id and raw numeric IDs from default aggregation.

Tables in query order — DimCategory, DimProduct, DimSupplier, DimWarehouse, DimManufacturingUnit, DimDate, FactInventorySnapshot, FactInventoryMovement, FactPurchase, FactSales, FactProduction, FactSupplierDelivery.

One | Many | Key
---|---|---
DimCategory | DimProduct | category
DimDate | FactInventorySnapshot | date
DimProduct | FactInventorySnapshot | product
DimWarehouse | FactInventorySnapshot | warehouse
DimManufacturingUnit | FactInventorySnapshot | unit
DimSupplier | FactInventorySnapshot | supplier
DimDate | FactInventoryMovement | date
DimWarehouse | FactInventoryMovement | warehouse
DimProduct | FactInventoryMovement | product
DimDate | FactPurchase | date
DimProduct | FactPurchase | product
DimWarehouse | FactPurchase | warehouse
DimSupplier | FactPurchase | supplier
DimDate | FactSales | date
DimProduct | FactSales | product
DimWarehouse | FactSales | warehouse
DimDate | FactProduction | date
DimProduct | FactProduction | product
DimWarehouse | FactProduction | warehouse
DimManufacturingUnit | FactProduction | unit
DimDate | FactSupplierDelivery | date
DimProduct | FactSupplierDelivery | product
DimWarehouse | FactSupplierDelivery | warehouse
DimSupplier | FactSupplierDelivery | supplier

## Report canvas

Use 16:9. Place page title and slicers in the top strip, four cards below, two chart panels side by side and a drill-through table along the bottom. Add date and row_id to the table with Do not summarize. The figures below come from SQLite. Apply the stated filters before comparing. Use Reset filters before each page test.

For snapshot pages select December 2025 for cards and categories. Use Edit interactions to keep trend charts on all 24 months. For flow pages use all periods. Use DimWarehouse[warehouse] and DimCategory[category] slicers. Product drill-through uses DimProduct[product]. Add Closing INR and Mean cover to tooltips. Use Reorder color as field value for replenishment formatting. Keep the ABC matrix on one month. Aggregate supplier and production rejects separately.

## 1. Executive Overview

Table **FactInventorySnapshot**. Filter — date='2025-12-01'.

Cards — Total value (107,306,547.00) · Total closing (240,365.00) · Total short (405.00) · Total reorder (126,646.00).

Left panel — line chart with date on axis and Sum of value. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

Right panel — bar chart with warehouse on axis and Sum of value.

## 2. Inventory Analysis

Table **FactInventorySnapshot**. Filter — date='2025-12-01'.

Cards — Total value (107,306,547.00) · Mean turnover (16.41) · Mean dio (43.24) · Mean cover (56.97).

Left panel — line chart with date on axis and Sum of demand, forecast. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

Right panel — bar chart with speed on axis and Sum of value.

## 3. ABC and XYZ Classification

Table **FactInventorySnapshot**. Filter — date='2025-12-01'.

Cards — Total value (107,306,547.00) · Total usage (58,761,747.00).

Left panel — descending product bars with Usage to date. Add cumulative percent using a running sum visual calculation divided by the grand total.

Right panel — matrix with abc rows, xyz columns and Position count values.

## 4. Inventory Ageing

Table **FactInventorySnapshot**. Filter — date='2025-12-01'.

Cards — Total value (107,306,547.00) · Mean age (12.91) · Total excess (78,229.00).

Left panel — bar chart with speed on axis and Sum of value.

Right panel — bar chart with age on axis and Sum of closing.

## 5. Procurement Analysis

Table **FactPurchase**. Filter — all rows.

Cards — Total spend (901,963,770.00) · Total ppv (4,000,289.00) · Mean price (454.55).

Left panel — bar chart with category on axis and Sum of spend.

Right panel — line chart with date on axis and Average of price. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

## 6. Supplier Performance

Table **FactSupplierDelivery**. Filter — all rows.

Cards — Mean score (72.65) · Mean ontime (62.94%) · Mean lead (10.43) · Total rejects (86,612.00).

Left panel — bar chart with supplier on axis and Average of score.

Right panel — bar chart with supplier on axis and Sum of rejects.

## 7. Production Analysis

Table **FactProduction**. Filter — all rows.

Cards — Total planned (1,428,227.00) · Total actual (1,324,449.00) · Mean achievement (91.93%) · Production rejects (57,651.00) · Total production_cost (628,570,849.00).

Left panel — line chart with date on axis and Sum of planned, actual. Use the calendar axis. Exclude blank forecast periods for a demand comparison.

Right panel — bar chart with unit on axis and Sum of waste.

## 8. Warehouse Analysis

Table **FactInventorySnapshot**. Filter — date='2025-12-01'.

Cards — Total value (107,306,547.00) · Mean utilization (13.35%) · Total closing (240,365.00).

Left panel — bar chart with warehouse on axis and Sum of value.

Right panel — bar chart with warehouse on axis and Average of utilization.

## 9. Reorder Recommendations

Table **FactInventorySnapshot**. Filter — date='2025-12-01' AND reorder>0.

Cards — Total reorder (126,646.00) · Total safety (20,152.00) · Total excess (0.00).

Left panel — bar chart with category on axis and Sum of reorder.

Right panel — bar chart with warehouse on axis and Sum of short.

## Refresh

Rebuild the pipeline with Excel closed, refresh all queries, confirm the source filter and compare these totals. When the numbers differ, check calendar scope, relationship direction and hidden visual filters first.
