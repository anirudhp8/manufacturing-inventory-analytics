import json
import sqlite3
import sys
from importlib.metadata import version
from pathlib import Path

import pandas as pd


def write(path, content):
    Path(path).write_text(content + "\n", encoding="utf8")


def assets():
    db = sqlite3.connect("output/analysis.db")
    tables = [x[0] for x in db.execute("select name from sqlite_master where type='table'")]
    primary = "FactInventorySnapshot"
    dims = {
        "DimDate": "date",
        "DimProduct": "product",
        "DimSupplier": "supplier",
        "DimWarehouse": "warehouse",
        "DimManufacturingUnit": "unit",
        "DimCategory": "category",
        "Products": "key",
        "Categories": "category",
    }
    order = sorted(
        tables, key=lambda t: 0 if t in ["Categories", "DimCategory"] else 1 if t in dims else 2
    )
    ddl = []
    links = []
    guide = []
    types = {
        "INTEGER": "BIGINT",
        "REAL": "FLOAT",
        "TEXT": "NVARCHAR(200)",
        "TIMESTAMP": "DATETIME2",
    }
    m = []
    for t in order:
        cols = {x[1]: x[2] for x in db.execute(f"pragma table_info({t})")}
        frame = pd.read_sql(f"select * from {t} limit 12", db)
        frame.to_csv("sample/" + t + ".csv", index=False)
        defs = []
        conversions = []
        guide.append(
            "## "
            + t
            + " · "
            + str(db.execute(f"select count(*) from {t}").fetchone()[0])
            + " rows\n\nField | Storage | Example\n---|---|---"
        )
        for c, k in cols.items():
            tp = (
                "DATE"
                if c in ("date", "due", "order_date", "receipt_date", "last")
                else "NVARCHAR(MAX)"
                if c in ["description", "title", "url", "error"]
                else types.get(k, "NVARCHAR(200)")
            )
            if c in [
                "product",
                "supplier",
                "warehouse",
                "unit",
                "item",
                "po",
                "ordered",
                "stock",
                "reviews",
                "count",
                "failed",
            ]:
                tp = "BIGINT"
            if c == "key":
                tp = "NVARCHAR(200)"
            col = f"[{c}] {tp}"
            if c == "row_id":
                col += " PRIMARY KEY"
            if dims.get(t) == c:
                col += " UNIQUE"
            for d, key in dims.items():
                if (
                    d in tables
                    and d != t
                    and c == key
                    and (
                        t.startswith("Fact")
                        or t.endswith("History")
                        or t in ["DimProduct", "Products"]
                    )
                ):
                    if c == "category" and t not in ["Products", "DimProduct"]:
                        continue
                    col += f" REFERENCES [{d}]([{c}])"
                    links.append(f'    {d} ||--o{{ {t} : "{c}"')
            defs.append(col)
            mt = {
                "BIGINT": "Int64.Type",
                "DATE": "type date",
                "FLOAT": "type number",
                "DATETIME2": "type datetime",
            }.get(tp, "type text")
            conversions.append('{"' + c + '", ' + mt + "}")
            ex = str(frame[c].iloc[0])[:48] if len(frame) else "—"
            guide.append(f"{c} | {tp} | {ex}")
        ddl.append("CREATE TABLE [" + t + "] (\n  " + ",\n  ".join(defs) + "\n);")
        if "date" in cols and t != "DimDate":
            ddl.append(f"CREATE INDEX ix_{t} ON [{t}]([date]);")
        m.append(
            "// "
            + t
            + '\nlet\n  Raw = Csv.Document(File.Contents(Folder & "/'
            + t
            + '.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),\n  Headers = Table.PromoteHeaders(Raw),\n  NonBlank = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers)),\n  Typed = Table.TransformColumnTypes(NonBlank, {'
            + ", ".join(conversions)
            + '}, "en-US")\nin Typed'
        )
    write(
        "DATA_DICTIONARY.md",
        "# Field reference\n\nSee KPI_DEFINITIONS.md for derived values. Types refer to SQL Server imports. row_id identifies a row within a refresh.\n\n"
        + "\n".join(guide),
    )
    write("model.m", "\n\n".join(m))
    write(
        "DATABASE_DESIGN.md",
        "# Relationships\n\n"
        + Path("grain.txt").read_text()
        + "\n\n```mermaid\nerDiagram\n"
        + "\n".join(links)
        + "\n```\n\nFilter from the unique dimension to the many side. Keep unmapped and invalid rows visible. SQLite uses row_id unique indexes and date indexes. The SQL Server import schema enforces the illustrated dimension references. Load dimensions first in script order. Use a fresh database and map CSV headers explicitly. Compare an indexed date range to filtering on YEAR(date) in the actual plan. Avoid functions on indexed columns.",
    )
    write(
        "sqlserver.sql",
        f"CREATE DATABASE [Demo{primary}];\nGO\nUSE [Demo{primary}];\nGO\n"
        + "\n".join(ddl)
        + f"\nGO\nCREATE VIEW dbo.overview AS SELECT * FROM dbo.[{primary}];\nGO\nCREATE PROCEDURE dbo.ReviewPeriod @start DATE,@stop DATE AS SELECT * FROM dbo.overview WHERE [date]>=@start AND [date]<@stop;\nGO\n",
    )
    write(
        "sqlite.sql",
        ";\n".join(r[0] for r in db.execute("select sql from sqlite_master where sql is not null"))
        + ";",
    )
    rows = json.loads(Path("questions.json").read_text())
    queries = Path("analytics.sql").read_text().strip().rstrip(";").split(";")
    findings = [
        "# Findings from the seeded demonstration",
        "Run the numbered statements in analytics.sql against output/analysis.db. Results show the leading group with ties broken by key. All inferences are hypotheses.",
    ]
    for j, (row, sql) in enumerate(zip(rows[:10], queries)):
        question, key, agg, action, why, *_ = row.split("|")
        val, result = db.execute(sql).fetchone()
        findings.append(
            f"## {j + 1}. {question}\n\nGrouping by {key} and ranking {agg} gives **{val}** at **{result:,.4f}**. {why} could explain the pattern. {action}. The synthetic ranking cannot establish cause or commercial impact."
        )
    write("BUSINESS_INSIGHTS.md", "\n\n".join(findings))
    write(
        "versions.txt",
        sys.version.split()[0]
        + "\n"
        + "\n".join(
            p + "==" + version(p)
            for p in [
                "pandas",
                "numpy",
                "streamlit",
                "plotly",
                "openpyxl",
                "xlsxwriter",
                "pytest",
                "ruff",
            ]
            + (["scrapy"] if "Products" in tables else [])
        ),
    )
    db.close()


if __name__ == "__main__":
    Path("sample").mkdir(exist_ok=True)
    assets()
