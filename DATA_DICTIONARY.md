# Field reference

See KPI_DEFINITIONS.md for derived values. Types refer to SQL Server imports. row_id identifies a row within a refresh.

## DimCategory · 5 rows

Field | Storage | Example
---|---|---
category | NVARCHAR(200) | Raw
row_id | BIGINT | 0
## DimProduct · 1200 rows

Field | Storage | Example
---|---|---
product | BIGINT | 0
category | NVARCHAR(200) | Raw
cost | BIGINT | 98
row_id | BIGINT | 0
## DimSupplier · 125 rows

Field | Storage | Example
---|---|---
supplier | BIGINT | 0
row_id | BIGINT | 0
## DimWarehouse · 6 rows

Field | Storage | Example
---|---|---
warehouse | BIGINT | 0
row_id | BIGINT | 0
## DimManufacturingUnit · 3 rows

Field | Storage | Example
---|---|---
unit | BIGINT | 0
row_id | BIGINT | 0
## DimDate · 731 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
year | BIGINT | 2024
month | NVARCHAR(200) | 2024-01
row_id | BIGINT | 0
## FactInventorySnapshot · 57600 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
product | BIGINT | 893
warehouse | BIGINT | 5
unit | BIGINT | 2
supplier | BIGINT | 54
category | NVARCHAR(200) | Consumable
opening | BIGINT | 92
closing | BIGINT | 80
value | BIGINT | 66640
cost | BIGINT | 833
demand | BIGINT | 88
issued | BIGINT | 88
usage | BIGINT | 73304
short | BIGINT | 0
mean_demand | FLOAT | 88.0
sigma | FLOAT | 0.0
avg_balance | FLOAT | 80.0
turnover | FLOAT | 13.2
dio | FLOAT | 27.651515151515152
cover | FLOAT | 27.272727272727273
safety | FLOAT | 0.0
rop | FLOAT | 42.0
eoq | FLOAT | 80.0
reorder | FLOAT | 0.0
excess | FLOAT | 0.0
utilization | FLOAT | 0.10666666666666667
last | NVARCHAR(200) | 2024-01-01 00:00:00
age | BIGINT | 0
speed | NVARCHAR(200) | Fast
xyz | NVARCHAR(200) | X
running | BIGINT | 73304
share | FLOAT | 0.0011156758823365575
abc | NVARCHAR(200) | A
forecast | FLOAT | None
row_id | BIGINT | 0
## FactInventoryMovement · 230400 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
warehouse | BIGINT | 0
product | BIGINT | 0
sequence | BIGINT | 0
movement | NVARCHAR(200) | Purchase
quantity | BIGINT | 63
row_id | BIGINT | 0
## FactPurchase · 34560 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
product | BIGINT | 0
warehouse | BIGINT | 0
supplier | BIGINT | 0
category | NVARCHAR(200) | Raw
price | BIGINT | 95
actual | BIGINT | 63
spend | BIGINT | 5985
ppv | BIGINT | -189
spend_share | FLOAT | 0.00016096057181370883
row_id | BIGINT | 0
## FactSales · 11520 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
product | BIGINT | 2
warehouse | BIGINT | 0
issued | BIGINT | 53
usage | BIGINT | 29945
row_id | BIGINT | 0
## FactProduction · 23040 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
product | BIGINT | 1
warehouse | BIGINT | 0
unit | BIGINT | 0
planned | BIGINT | 68
actual | BIGINT | 65
material | BIGINT | 66
rejects | BIGINT | 1
waste | BIGINT | 1
production_cost | BIGINT | 44538
rejection_rate | FLOAT | 0.015151515151515152
material_variance | BIGINT | 1
achievement | FLOAT | 0.9558823529411765
yield_pct | FLOAT | 0.9848484848484849
row_id | BIGINT | 0
## FactSupplierDelivery · 34560 rows

Field | Storage | Example
---|---|---
date | DATE | 2024-01-01
product | BIGINT | 0
warehouse | BIGINT | 0
supplier | BIGINT | 0
actual | BIGINT | 63
rejects | BIGINT | 4
lead | BIGINT | 9
ontime | BIGINT | 1
score | FLOAT | 98.2089552238806
rejection_rate | FLOAT | 0.05970149253731343
row_id | BIGINT | 0
