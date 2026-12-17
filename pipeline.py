import json
import logging
import sqlite3
from pathlib import Path

import pandas as pd

from model import build
from reporting import report

root = Path("output")
cfg = json.loads(Path("config.json").read_text())

DIMENSIONS = {
    "DimDate": "date",
    "DimSupplier": "supplier",
    "DimProduct": "product",
    "DimCategory": "category",
    "DimWarehouse": "warehouse",
    "DimManufacturingUnit": "unit",
    "Categories": "category",
    "Products": "key",
}


def save(db, name, f, names):
    definitions = []
    for col, kind in f.dtypes.items():
        sqltype = "INTEGER" if kind.kind in "iub" else "REAL" if kind.kind == "f" else "TEXT"
        definition = f'"{col}" {sqltype}'
        if col == "row_id":
            definition += " PRIMARY KEY"
        if DIMENSIONS.get(name) == col:
            definition += " UNIQUE"
        for dim, key in DIMENSIONS.items():
            if (
                dim in names
                and dim != name
                and key == col
                and (
                    name.startswith("Fact")
                    or name.endswith("History")
                    or name in ("Products", "DimProduct")
                )
            ):
                if key == "category" and name not in ("Products", "DimProduct"):
                    continue
                definition += f' REFERENCES {dim}("{key}")'
        definitions.append(definition)
    db.execute(f"CREATE TABLE {name} (" + ", ".join(definitions) + ")")
    f.to_sql(name, db, index=False, if_exists="append", chunksize=5000)
    if {"product", "warehouse", "date"} <= set(f):
        db.execute(f"CREATE INDEX composite_{name} ON {name}(product,warehouse,date)")


def run():
    root.mkdir(exist_ok=True)
    tables = build(root, cfg)
    main = next(iter(tables.values()))
    dates = pd.date_range(
        main.date.min().replace(month=1, day=1), main.date.max().replace(month=12, day=31)
    )
    tables["DimDate"] = pd.DataFrame(
        dict(date=dates, year=dates.year, month=dates.strftime("%Y-%m"))
    )
    import tempfile

    with tempfile.NamedTemporaryFile(dir=root, delete=False, suffix=".tmp") as temp:
        staging = Path(temp.name)
    with sqlite3.connect(staging) as db:
        db.execute("PRAGMA foreign_keys=ON")
        for name in sorted(
            tables,
            key=lambda t: 0 if t in ("DimCategory", "Categories") else 1 if t in DIMENSIONS else 2,
        ):
            f = tables[name].copy()
            tables[name] = f
            if "date" in f:
                f["date"] = pd.to_datetime(f.date).dt.strftime("%Y-%m-%d")
            if "row_id" not in f:
                f["row_id"] = range(len(f))
            save(db, name, f, tables)
            if "date" in f:
                db.execute(f"CREATE INDEX dt_{name} ON {name}(date)")
            f.to_csv(root / (name + ".csv"), index=False)
            logging.info("%s %s", name, len(f))
        db.execute("CREATE VIEW overview AS SELECT * FROM " + next(iter(tables)))
    db.close()
    staging.replace(root / "analysis.db")
    report(tables, root / "report.xlsx")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run()
