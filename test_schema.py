import sqlite3
from pathlib import Path


def test_reference_integrity():
    with sqlite3.connect("output/analysis.db") as db:
        assert not db.execute("PRAGMA foreign_key_check").fetchall()
        assert db.execute("select count(*)=count(distinct row_id) from overview").fetchone()[0]
    with sqlite3.connect(":memory:") as db:
        db.executescript(Path("sqlite.sql").read_text())
        assert db.execute("select count(*) from overview").fetchone()[0] == 0
