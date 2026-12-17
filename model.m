// DimCategory
let
  Raw = Csv.Document(File.Contents(Folder & "/DimCategory.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"category", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DimProduct
let
  Raw = Csv.Document(File.Contents(Folder & "/DimProduct.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"product", Int64.Type}, {"category", type text}, {"cost", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DimSupplier
let
  Raw = Csv.Document(File.Contents(Folder & "/DimSupplier.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"supplier", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DimWarehouse
let
  Raw = Csv.Document(File.Contents(Folder & "/DimWarehouse.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"warehouse", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DimManufacturingUnit
let
  Raw = Csv.Document(File.Contents(Folder & "/DimManufacturingUnit.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"unit", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// DimDate
let
  Raw = Csv.Document(File.Contents(Folder & "/DimDate.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"year", Int64.Type}, {"month", type text}, {"row_id", Int64.Type}}, "en-US")
in Typed

// FactInventorySnapshot
let
  Raw = Csv.Document(File.Contents(Folder & "/FactInventorySnapshot.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"product", Int64.Type}, {"warehouse", Int64.Type}, {"unit", Int64.Type}, {"supplier", Int64.Type}, {"category", type text}, {"opening", Int64.Type}, {"closing", Int64.Type}, {"value", Int64.Type}, {"cost", Int64.Type}, {"demand", Int64.Type}, {"issued", Int64.Type}, {"usage", Int64.Type}, {"short", Int64.Type}, {"mean_demand", type number}, {"sigma", type number}, {"avg_balance", type number}, {"turnover", type number}, {"dio", type number}, {"cover", type number}, {"safety", type number}, {"rop", type number}, {"eoq", type number}, {"reorder", type number}, {"excess", type number}, {"utilization", type number}, {"last", type date}, {"age", Int64.Type}, {"speed", type text}, {"xyz", type text}, {"running", Int64.Type}, {"share", type number}, {"abc", type text}, {"forecast", type number}, {"row_id", Int64.Type}}, "en-US")
in Typed

// FactInventoryMovement
let
  Raw = Csv.Document(File.Contents(Folder & "/FactInventoryMovement.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"warehouse", Int64.Type}, {"product", Int64.Type}, {"sequence", Int64.Type}, {"movement", type text}, {"quantity", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// FactPurchase
let
  Raw = Csv.Document(File.Contents(Folder & "/FactPurchase.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"product", Int64.Type}, {"warehouse", Int64.Type}, {"supplier", Int64.Type}, {"category", type text}, {"price", Int64.Type}, {"actual", Int64.Type}, {"spend", Int64.Type}, {"ppv", Int64.Type}, {"spend_share", type number}, {"row_id", Int64.Type}}, "en-US")
in Typed

// FactSales
let
  Raw = Csv.Document(File.Contents(Folder & "/FactSales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"product", Int64.Type}, {"warehouse", Int64.Type}, {"issued", Int64.Type}, {"usage", Int64.Type}, {"row_id", Int64.Type}}, "en-US")
in Typed

// FactProduction
let
  Raw = Csv.Document(File.Contents(Folder & "/FactProduction.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"product", Int64.Type}, {"warehouse", Int64.Type}, {"unit", Int64.Type}, {"planned", Int64.Type}, {"actual", Int64.Type}, {"material", Int64.Type}, {"rejects", Int64.Type}, {"waste", Int64.Type}, {"production_cost", Int64.Type}, {"rejection_rate", type number}, {"material_variance", Int64.Type}, {"achievement", type number}, {"yield_pct", type number}, {"row_id", Int64.Type}}, "en-US")
in Typed

// FactSupplierDelivery
let
  Raw = Csv.Document(File.Contents(Folder & "/FactSupplierDelivery.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
  Headers = Table.PromoteHeaders(Raw),
  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),
  Typed = Table.TransformColumnTypes(NonBlank, {{"date", type date}, {"product", Int64.Type}, {"warehouse", Int64.Type}, {"supplier", Int64.Type}, {"actual", Int64.Type}, {"rejects", Int64.Type}, {"lead", Int64.Type}, {"ontime", Int64.Type}, {"score", type number}, {"rejection_rate", type number}, {"row_id", Int64.Type}}, "en-US")
in Typed
