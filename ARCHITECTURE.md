# Local architecture

```mermaid
flowchart LR
  A["Fixed-seed monthly stock and production simulation"] --> B["model.py"] --> C["pipeline.py"]
  C --> D[(SQLite)] --> E[Streamlit]
  C --> F[Excel]
  C --> G[CSV for Power BI]
```

Data access stays in the pipeline. app.py reads a database snapshot keyed by file modification time. reporting.py builds independent Excel sheets. A temporary database is promoted after the relational load succeeds. CSVs and workbook publish separately, so check all outputs after an interrupted run.

InventorySnapshot holds one month-end observation per product and warehouse, keyed by the first day of its month. Movement adds a sequence within that grain. Purchase and SupplierDelivery represent one procurement batch at that grain for purchased items. Production covers one manufactured batch per plant SKU per month. Sales holds one monthly issue for each finished SKU and site. Product maps to category. Dates, warehouses, suppliers and units are unique in their respective dimensions.