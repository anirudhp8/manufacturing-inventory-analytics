CREATE DATABASE [DemoFactInventorySnapshot];
GO
USE [DemoFactInventorySnapshot];
GO
CREATE TABLE [DimCategory] (
  [category] NVARCHAR(200) UNIQUE,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DimProduct] (
  [product] BIGINT UNIQUE,
  [category] NVARCHAR(200) REFERENCES [DimCategory]([category]),
  [cost] BIGINT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DimSupplier] (
  [supplier] BIGINT UNIQUE,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DimWarehouse] (
  [warehouse] BIGINT UNIQUE,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DimManufacturingUnit] (
  [unit] BIGINT UNIQUE,
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [DimDate] (
  [date] DATE UNIQUE,
  [year] BIGINT,
  [month] NVARCHAR(200),
  [row_id] BIGINT PRIMARY KEY
);
CREATE TABLE [FactInventorySnapshot] (
  [date] DATE REFERENCES [DimDate]([date]),
  [product] BIGINT REFERENCES [DimProduct]([product]),
  [warehouse] BIGINT REFERENCES [DimWarehouse]([warehouse]),
  [unit] BIGINT REFERENCES [DimManufacturingUnit]([unit]),
  [supplier] BIGINT REFERENCES [DimSupplier]([supplier]),
  [category] NVARCHAR(200),
  [opening] BIGINT,
  [closing] BIGINT,
  [value] BIGINT,
  [cost] BIGINT,
  [demand] BIGINT,
  [issued] BIGINT,
  [usage] BIGINT,
  [short] BIGINT,
  [mean_demand] FLOAT,
  [sigma] FLOAT,
  [avg_balance] FLOAT,
  [turnover] FLOAT,
  [dio] FLOAT,
  [cover] FLOAT,
  [safety] FLOAT,
  [rop] FLOAT,
  [eoq] FLOAT,
  [reorder] FLOAT,
  [excess] FLOAT,
  [utilization] FLOAT,
  [last] NVARCHAR(200),
  [age] BIGINT,
  [speed] NVARCHAR(200),
  [xyz] NVARCHAR(200),
  [running] BIGINT,
  [share] FLOAT,
  [abc] NVARCHAR(200),
  [forecast] FLOAT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_FactInventorySnapshot ON [FactInventorySnapshot]([date]);
CREATE TABLE [FactInventoryMovement] (
  [date] DATE REFERENCES [DimDate]([date]),
  [warehouse] BIGINT REFERENCES [DimWarehouse]([warehouse]),
  [product] BIGINT REFERENCES [DimProduct]([product]),
  [sequence] BIGINT,
  [movement] NVARCHAR(200),
  [quantity] BIGINT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_FactInventoryMovement ON [FactInventoryMovement]([date]);
CREATE TABLE [FactPurchase] (
  [date] DATE REFERENCES [DimDate]([date]),
  [product] BIGINT REFERENCES [DimProduct]([product]),
  [warehouse] BIGINT REFERENCES [DimWarehouse]([warehouse]),
  [supplier] BIGINT REFERENCES [DimSupplier]([supplier]),
  [category] NVARCHAR(200),
  [price] BIGINT,
  [actual] BIGINT,
  [spend] BIGINT,
  [ppv] BIGINT,
  [spend_share] FLOAT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_FactPurchase ON [FactPurchase]([date]);
CREATE TABLE [FactSales] (
  [date] DATE REFERENCES [DimDate]([date]),
  [product] BIGINT REFERENCES [DimProduct]([product]),
  [warehouse] BIGINT REFERENCES [DimWarehouse]([warehouse]),
  [issued] BIGINT,
  [usage] BIGINT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_FactSales ON [FactSales]([date]);
CREATE TABLE [FactProduction] (
  [date] DATE REFERENCES [DimDate]([date]),
  [product] BIGINT REFERENCES [DimProduct]([product]),
  [warehouse] BIGINT REFERENCES [DimWarehouse]([warehouse]),
  [unit] BIGINT REFERENCES [DimManufacturingUnit]([unit]),
  [planned] BIGINT,
  [actual] BIGINT,
  [material] BIGINT,
  [rejects] BIGINT,
  [waste] BIGINT,
  [production_cost] BIGINT,
  [rejection_rate] FLOAT,
  [material_variance] BIGINT,
  [achievement] FLOAT,
  [yield_pct] FLOAT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_FactProduction ON [FactProduction]([date]);
CREATE TABLE [FactSupplierDelivery] (
  [date] DATE REFERENCES [DimDate]([date]),
  [product] BIGINT REFERENCES [DimProduct]([product]),
  [warehouse] BIGINT REFERENCES [DimWarehouse]([warehouse]),
  [supplier] BIGINT REFERENCES [DimSupplier]([supplier]),
  [actual] BIGINT,
  [rejects] BIGINT,
  [lead] BIGINT,
  [ontime] BIGINT,
  [score] FLOAT,
  [rejection_rate] FLOAT,
  [row_id] BIGINT PRIMARY KEY
);
CREATE INDEX ix_FactSupplierDelivery ON [FactSupplierDelivery]([date]);
GO
CREATE VIEW dbo.overview AS SELECT * FROM dbo.[FactInventorySnapshot];
GO
CREATE PROCEDURE dbo.ReviewPeriod @start DATE,@stop DATE AS SELECT * FROM dbo.overview WHERE [date]>=@start AND [date]<@stop;
GO

