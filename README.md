# Manufacturing, Supply Chain and Inventory Intelligence Platform

Identify replenishment needs and compare warehouse balances, procurement and production performance. 230,400 movements for 1,200 products, six warehouses and 125 suppliers across 24 months. The monthly stock table contains 57,600 rows.

**ABC/XYZ segmentation · replenishment · production yield**  
Python 3.11 · pandas · NumPy · SQLite · SQL Server · Streamlit · Plotly · Excel · Power BI Desktop

[Download the Power BI report](powerbi/Manufacturing%20and%20Inventory.pbix?raw=true) · [Editable PBIP project](powerbi/Editable-PBIP.zip) · [Refresh instructions](POWER_BI_GUIDE.md)

![Executive overview of December closing inventory and replenishment by warehouse](docs/powerbi/01.jpg)

## December 2025 inventory decisions

The synthetic ledger closed at **₹107,306,547 across 240,365 units**. Of that value, **₹30,393,758 (28.3%)** had gone at least 180 days without an issue. Check whether idle stock can cover shortages at other sites before placing new orders.

The replenishment policy flagged **1,102 product and warehouse pairs**, including 405 stockouts, and recommended **126,646 units**. Review open purchase orders before accepting the recommendation.

![Inventory ageing and dead stock by warehouse](docs/powerbi/04.jpg)

All [65 DAX checks](powerbi/Validation.csv) and [11 group comparisons](powerbi/Groups.csv) passed. [View the nine report pages](docs/powerbi/).

## What the data shows

Warehouse 3 had INR 23,388,121 at standard cost in December 2025, including INR 6,941,851 with at least 180 days since issue. Check transfer options before new orders.

Filter the inventory page to warehouse 3 in December 2025. Compare idle value with reorder recommendations. [Review the calculations](BUSINESS_INSIGHTS.md).

## Quick start

From the repository root in PowerShell with Python 3.11 installed, run

~~~powershell
.\setup.ps1
.\run_tests.ps1
.\run_dashboard.ps1
~~~

Open [the local dashboard](http://127.0.0.1:8502) and stop with Ctrl+C. Setup installs into .venv and builds the offline demo. Run **.\run_pipeline.ps1** to refresh output/analysis.db, CSV exports and output/report.xlsx. Close Excel first. 

## How it works

A signed movement ledger feeds monthly snapshots and separate purchasing, sales, delivery and production facts. The pipeline writes a keyed SQLite database for Streamlit and exports analysis tables for Excel and Power BI.

![Production Analysis](docs/screenshots/07.png)

## Validation and scope

Run the business-rule and schema tests after generating the synthetic data. [Page gallery](docs/screenshots/)

The ledger tracks standardized units. Inactivity approximates stock age. Component issues and batch inputs are aggregate simulations without lot genealogy or a linked bill of materials. Add lot dates, BOM links and item-specific lead times before operational use.

[Native Power BI report and refresh guide](POWER_BI_GUIDE.md) · [Nine Desktop screenshots](docs/powerbi/) · [65 validation checks](powerbi/Validation.csv)

[Setup](SETUP_GUIDE.md) · [Architecture](ARCHITECTURE.md) · [Data model](DATABASE_DESIGN.md) · [Dictionary](DATA_DICTIONARY.md) · [KPI rules](KPI_DEFINITIONS.md) · [SQLite queries](analytics.sql) · [SQL Server queries](analytics_sqlserver.sql) · [Power BI build](POWER_BI_STEP_BY_STEP.md) · [Excel reporting](ADVANCED_EXCEL_GUIDE.md)

[Aniruddh Pandey](https://github.com/anirudhp8)
