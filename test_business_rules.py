import csv
import json
import math
import statistics
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


def test_independent_stock():
    cfg = json.loads(Path("config.json").read_text())

    def rows(table):
        with open("output/" + table + ".csv") as file:
            yield from csv.DictReader(file)

    costs = {r["product"]: int(r["cost"]) for r in rows("DimProduct")}
    delta = Counter()
    transfers = defaultdict(list)
    for r in rows("FactInventoryMovement"):
        key = r["product"], r["warehouse"]
        delta[r["date"], key] += int(r["quantity"])
        if r["movement"] == "Transfer":
            transfers[r["date"], key[0]].append((key[1], int(r["quantity"])))
    for pair in transfers.values():
        assert len(pair) == 2 and pair[0][0] != pair[1][0] and pair[0][1] == -pair[1][1]
    history = defaultdict(list)
    last = {}
    balances = {}
    usage = Counter()
    periods = defaultdict(list)
    for r in rows("FactInventorySnapshot"):
        periods[r["date"]].append(r)
    for day, records in sorted(periods.items()):
        assert len(records) == len({(r["product"], r["warehouse"]) for r in records}) == 2400
        totals = Counter()
        for r in records:
            p, w = r["product"], r["warehouse"]
            k = p, w
            opening = int(r["opening"])
            assert balances.get(k, opening) == opening
            balances[k] = opening + delta[day, k]
            value = balances[k] * costs[p]
            assert balances[k] == int(r["closing"]) and value == int(r["value"])
            d = date.fromisoformat(day)
            if int(r["issued"]):
                last[k] = d
            age = (d - last.get(k, date.fromisoformat(min(periods)))).days
            assert age == int(r["age"]) and (age >= cfg["dead_days"]) == (r["speed"] == "Dead")
            history[k].append(int(r["demand"]))
            avg = statistics.mean(history[k])
            sd = statistics.pstdev(history[k])
            cv = sd / avg if avg else math.inf
            assert r["xyz"] == ("X" if cv <= 0.25 else "Y" if cv <= 0.5 else "Z")
            safety = math.ceil(cfg["z"] * sd * math.sqrt(cfg["lead_days"] / 30))
            point = math.ceil(safety + avg * cfg["lead_days"] / 30)
            assert safety == float(r["safety"]) and point == float(r["rop"])
            assert float(r["reorder"]) == (float(r["eoq"]) if balances[k] <= point else 0)
            usage[k] += int(r["issued"]) * costs[p]
            assert usage[k] == int(r["running"])
            totals["all"] += value
            if w == "3":
                totals["site"] += value
                if age >= cfg["dead_days"]:
                    totals["dead"] += value
                if age >= 60:
                    totals["inactive"] += value
        total = sum(usage.values())
        running = 0
        for r in sorted(records, key=lambda x: -usage[x["product"], x["warehouse"]]):
            running += usage[r["product"], r["warehouse"]]
            assert r["abc"] == (
                "A" if running / total <= 0.8 else "B" if running / total <= 0.95 else "C"
            )
    print(day, totals, len(transfers))
