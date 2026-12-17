import sqlite3
from pathlib import Path

import openpyxl
import pandas as pd

root = Path("output")


def test_store():
    with sqlite3.connect(root / "analysis.db") as db:
        assert db.execute("pragma integrity_check").fetchone()[0] == "ok"
        assert db.execute("select count(*) from overview").fetchone()[0] > 100
        for query in Path("analytics.sql").read_text().split(";"):
            if query.strip():
                db.execute(query).fetchmany(3)


def test_workbook():
    wb = openpyxl.load_workbook(root / "report.xlsx", read_only=True, data_only=True)
    assert wb["Executive Summary"]["B2"].value > 100
    assert len(wb.sheetnames) >= 4
    wb.close()


def test_pages():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file("app.py", default_timeout=60).run()
    assert not app.exception
    for page in app.radio[0].options[1:]:
        app.radio[0].set_value(page).run()
        assert not app.exception
    app.radio[0].set_value(app.radio[0].options[0]).run()
    app.multiselect[0].select(app.multiselect[0].options[0]).run()
    assert not app.exception
    app.text_input[0].set_value("IMPOSSIBLE999").run()
    assert app.warning
    app.button[0].click().run()
    assert not app.exception and app.metric


def test_stock():
    m = pd.read_csv(root / "FactInventoryMovement.csv")
    s = pd.read_csv(root / "FactInventorySnapshot.csv")
    k = ["product", "warehouse", "date"]
    assert len(m) >= 100000 and s["product"].nunique() >= 1000
    assert not s.duplicated(k).any()
    assert m[m.movement == "Transfer"].groupby(["date", "product"]).quantity.sum().eq(0).all()
    f = s.merge(m.groupby(k, as_index=False).quantity.sum(), on=k, validate="1:1")
    assert len(f) == len(s)
    assert (f.opening + f.quantity == f.closing).all()
    assert (f.closing >= 0).all()
    f = f.sort_values(k)
    prior = f.groupby(k[:2]).closing.shift()
    assert (prior.fillna(f.opening) == f.opening).all()
    assert (f.closing * f.cost == f.value).all()
    assert (f[f.closing > f.rop].reorder == 0).all()
    assert f.forecast.isna().sum() == 3 * 2400


def test_zero():
    from model import ratio

    assert pd.isna(ratio(pd.Series([1]), pd.Series([0]))[0])
