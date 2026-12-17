# Relationships

InventorySnapshot holds one month-end observation per product and warehouse, keyed by the first day of its month. Movement adds a sequence within that grain. Purchase and SupplierDelivery represent one procurement batch at that grain for purchased items. Production covers one manufactured batch per plant SKU per month. Sales holds one monthly issue for each finished SKU and site. Product maps to category. Dates, warehouses, suppliers and units are unique in their respective dimensions.

```mermaid
erDiagram
    DimCategory ||--o{ DimProduct : "category"
    DimDate ||--o{ FactInventorySnapshot : "date"
    DimProduct ||--o{ FactInventorySnapshot : "product"
    DimWarehouse ||--o{ FactInventorySnapshot : "warehouse"
    DimManufacturingUnit ||--o{ FactInventorySnapshot : "unit"
    DimSupplier ||--o{ FactInventorySnapshot : "supplier"
    DimDate ||--o{ FactInventoryMovement : "date"
    DimWarehouse ||--o{ FactInventoryMovement : "warehouse"
    DimProduct ||--o{ FactInventoryMovement : "product"
    DimDate ||--o{ FactPurchase : "date"
    DimProduct ||--o{ FactPurchase : "product"
    DimWarehouse ||--o{ FactPurchase : "warehouse"
    DimSupplier ||--o{ FactPurchase : "supplier"
    DimDate ||--o{ FactSales : "date"
    DimProduct ||--o{ FactSales : "product"
    DimWarehouse ||--o{ FactSales : "warehouse"
    DimDate ||--o{ FactProduction : "date"
    DimProduct ||--o{ FactProduction : "product"
    DimWarehouse ||--o{ FactProduction : "warehouse"
    DimManufacturingUnit ||--o{ FactProduction : "unit"
    DimDate ||--o{ FactSupplierDelivery : "date"
    DimProduct ||--o{ FactSupplierDelivery : "product"
    DimWarehouse ||--o{ FactSupplierDelivery : "warehouse"
    DimSupplier ||--o{ FactSupplierDelivery : "supplier"
```

Filter from the unique dimension to the many side. Keep unmapped and invalid rows visible. SQLite uses row_id unique indexes and date indexes. The SQL Server import schema enforces the illustrated dimension references. Load dimensions first in script order. Use a fresh database and map CSV headers explicitly. Compare an indexed date range to filtering on YEAR(date) in the actual plan. Avoid functions on indexed columns.
