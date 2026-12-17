"""Compare native query output with independent SQLite aggregates, from project root."""

import csv
import json
import math
import sqlite3
from pathlib import Path

db = sqlite3.connect("file:output/analysis.db?mode=ro", uri=True)


def scalar(t, expr, where="1"):
    return db.execute(f"select {expr} from {t} where {where}").fetchone()[0]


s = "FactInventorySnapshot"
p = "FactPurchase"
b = "FactProduction"
delivery = "FactSupplierDelivery"
last = "date='2025-12-01'"
w = last + " and warehouse=3"
r = last + " and reorder>0"
e = {}
for table, where, sums, avgs, counts in [
    (
        s,
        last,
        "value closing usage demand short safety reorder excess issued opening",
        "cover dio utilization age turnover",
        "product warehouse",
    ),
    (p, "1", "spend ppv", "price", "supplier"),
    (b, "1", "planned actual waste production_cost material", "achievement yield_pct", "unit"),
    (delivery, "1", "rejects", "score ontime lead", ""),
]:
    for kind, columns, fn in [
        ("Total", sums, "sum"),
        ("Mean", avgs, "avg"),
        ("Distinct", counts, "count"),
    ]:
        for name in columns.split():
            e[kind + " " + name] = scalar(
                table, fn + "(" + ("distinct " if fn == "count" else "") + name + ")", where
            )
e["Closing INR"] = e["Total value"]
for before, month, growth in [("month", "2025-11", "MoM"), ("year", "2024-12", "YoY")]:
    base = scalar(s, "sum(value)", f"date='{month}-01'")
    e[f"Prior {before} INR"] = e[f"Previous {before}"] = base
    e[growth] = e[before.title() + " growth"] = e["Total value"] / base - 1
e.update(
    {
        "Weighted yield": scalar(b, "1.0*sum(actual)/sum(material)"),
        "Plan attainment": scalar(b, "1.0*sum(actual)/sum(planned)"),
        "Spend share": 1,
        "Report title": "Stock • Dec 2025",
        "Reorder color": "#B23E53",
        "Production rejects": scalar(b, "sum(rejects)"),
        "Rejected share": scalar(b, "1.0*sum(rejects)/sum(rejects+actual)"),
        "Dead INR": scalar(s, "sum(value)", last + " and age>=180"),
        "Demand units": scalar(s, "sum(demand)"),
        "Forecast units": scalar(s, "sum(forecast)"),
        "Position count": scalar(s, "count(*)"),
        "Usage to date": scalar(s, "sum(usage)"),
        "Mean demand": scalar(s, "avg(demand)"),
        "Latest positions": scalar(s, "count(*)", last),
        "Comparable demand": scalar(s, "sum(demand)", "forecast is not null"),
        "Active suppliers": scalar(delivery, "count(distinct supplier)"),
        "Priority positions": scalar(s, "count(*)", r),
        "Exposure to stockouts": scalar(s, "sum(short)", r),
        "Safety to reorder": scalar(s, "sum(safety)", r),
        "Excess to reorder": scalar(s, "sum(excess)", r),
        "Usage share": 1,
        "W3": scalar(s, "sum(value)", w),
        "Dead W3": scalar(s, "sum(value)", w + " and age>=180"),
    }
)
a = json.loads(Path("powerbi/desktop-results.json").read_text(encoding="utf-8-sig"))
assert a.keys() == e.keys(), (a.keys() - e.keys(), e.keys() - a.keys())
assert [
    e[k] for k in ["W3", "Dead W3", "Total value", "Total closing", "Total reorder", "Total short"]
] == [23388121, 6941851, 107306547, 240365, 126646, 405]
with open("powerbi/Validation.csv", "w", newline="", encoding="utf-8-sig") as dst:
    out = csv.writer(dst)
    out.writerow(["Measure or control", "Power BI Desktop", "SQLite or policy", "Result"])
    for key, expected in e.items():
        actual = a[key]
        ok = (
            actual == expected
            if isinstance(expected, str)
            else math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-8)
        )
        assert ok, (key, actual, expected)
        out.writerow([key, actual, expected, "PASS"])
print(len(e), "checks passed")

# Check that no historical group contributes a stale balance at the close.
with open("powerbi/Groups.csv", "w", newline="", encoding="utf-8-sig") as dst:
    out = csv.writer(dst)
    out.writerow(
        ["Dimension", "Group", "Desktop units", "SQL units", "Desktop INR", "SQL INR", "Result"]
    )
    for column in ("abc", "xyz", "age", "speed"):
        rows = Path(f"powerbi/{column}.tsv").read_text(encoding="utf-8-sig").splitlines()
        actual = sorted(
            (key, int(q), int(v)) for key, q, v in csv.reader(filter(None, rows), delimiter="\t")
        )
        expected = sorted(
            (str(key), q, v)
            for key, q, v in db.execute(
                f"select {column},sum(closing),sum(value) from {s} where {last} group by {column}"
            )
        )
        assert actual == expected, (column, actual, expected)
        for (key, q, v), (_, sq, sv) in zip(actual, expected):
            out.writerow([column, key, q, sq, v, sv, "PASS"])
        print(column, len(actual), "groups passed")
db.close()
