import numpy as np
import pandas as pd


def ratio(a, b):
    return a / b.replace(0, np.nan)


def build(root, cfg):
    if (
        min(cfg["capacity"], cfg["holding"], cfg["lead_days"], cfg["order_cost"]) <= 0
        or min(cfg["z"], cfg["dead_days"]) < 0
    ):
        raise ValueError("Invalid inventory policy")
    rng = np.random.default_rng(42)
    sku = np.arange(2400)
    kind = np.take(["Raw", "WIP", "Finished", "Consumable", "Packaging"], sku % 5)
    cost = rng.integers(25, 850, len(sku))[sku // 10 * 10 + sku % 5]
    warehouse = sku // 5 % 6
    supplier = sku // 5 % 125
    products = pd.DataFrame(dict(product=sku, category=kind, cost=cost, supplier=supplier))
    balance = rng.integers(25, 150, len(sku))
    flows = []
    snapshots = []
    for m, date in enumerate(pd.date_range("2024-01-01", periods=24, freq="MS")):

        def pick(a, b):
            return rng.integers(a, b, len(sku))

        planned = pick(30, 95)
        rejects = pick(0, 6)
        actual = planned - rejects - pick(0, 5)
        returned = pick(0, 3)
        demand = pick(34, 90)
        demand[(sku % 19 == 0) & (m >= 16)] = 0
        opening = balance.copy()
        # Pair neighboring plants within each category
        transfer = np.where(warehouse % 2 == 0, -2, 2)
        available = opening + actual + returned + transfer
        issued = np.minimum(demand, available)
        balance = available - issued
        prod = np.isin(kind, ["WIP", "Finished"])
        lead = pick(3, 19)
        price = cost + pick(-5, 10)
        raw = pd.DataFrame(
            dict(
                date=date,
                product=sku,
                warehouse=warehouse,
                unit=warehouse // 2,
                supplier=supplier,
                category=kind,
                opening=opening,
                closing=balance,
                value=balance * cost,
                cost=cost,
                demand=demand,
                issued=issued,
                usage=issued * cost,
                short=(issued < demand).astype(int),
                planned=planned,
                actual=actual,
                rejects=rejects,
                lead=lead,
                ontime=(lead <= 12).astype(int),
                price=price,
                spend=price * actual,
                ppv=(price - cost) * actual,
                material=actual + rejects + pick(0, 4),
                returned=returned,
            )
        )
        raw["waste"] = raw.material - actual
        raw["production_cost"] = raw.material * cost + 12 * actual
        raw["produced"] = prod
        snapshots.append(raw)
        for seq, (label, qty) in enumerate(
            [
                (np.where(prod, "Production", "Purchase"), actual),
                ("Return", returned),
                ("Transfer", transfer),
                (np.where(kind == "Finished", "Sale", "Consumption"), -issued),
            ]
        ):
            moves = raw[["date", "warehouse", "product"]].copy()
            moves["sequence"] = seq
            moves["movement"] = label
            moves["quantity"] = qty
            flows.append(moves)
    f = pd.concat(snapshots, ignore_index=True)
    moves = pd.concat(flows, ignore_index=True)
    # Transfer within matched plants. Both plants must carry the same SKU.
    for df in [f, moves, products]:
        df["product"] = df["product"] // 10 * 10 + df["product"] % 5
    products = products.drop_duplicates("product")

    def fact(df, fields):
        return df[["date", "product", "warehouse", *fields.split()]].copy()

    buy = f[~f.produced]
    prod = f[f.produced]
    inv = f.drop(
        columns="planned actual rejects lead ontime price spend ppv material returned waste production_cost produced".split()
    ).copy()
    group = inv.groupby(["product", "warehouse"])
    inv["mean_demand"] = group.demand.transform(lambda x: x.expanding().mean())
    inv["sigma"] = group.demand.transform(lambda x: x.expanding().std(ddof=0))
    inv["avg_balance"] = group.closing.transform(lambda x: x.expanding().mean())
    inv["turnover"] = ratio(group.issued.cumsum() * 12 / (group.cumcount() + 1), inv.avg_balance)
    inv["dio"] = 365 / inv.turnover.replace(0, np.nan)
    inv["cover"] = ratio(inv.closing * 30, inv.mean_demand)
    inv["safety"] = np.ceil(cfg["z"] * inv.sigma * np.sqrt(cfg["lead_days"] / 30))
    inv["rop"] = np.ceil(inv.safety + inv.mean_demand * cfg["lead_days"] / 30)
    inv["eoq"] = np.ceil(
        np.sqrt(24 * inv.mean_demand * cfg["order_cost"] / (inv.cost * cfg["holding"]))
    )
    inv["reorder"] = inv.eoq.where(inv.closing <= inv.rop, 0)
    inv["excess"] = (inv.closing - inv.rop - inv.eoq).clip(lower=0)
    inv["utilization"] = inv.closing / cfg["capacity"]
    inv["last"] = inv.date.where(inv.issued > 0)
    inv["age"] = (inv.date - group["last"].ffill().fillna(inv.date.min())).dt.days
    inv["speed"] = np.select(
        [inv.age >= cfg["dead_days"], inv.age >= 60, inv.issued < 45],
        ["Dead", "Idle", "Slow"],
        "Fast",
    )
    inv["xyz"] = pd.cut(
        ratio(inv.sigma, inv.mean_demand).fillna(999), [-1, 0.25, 0.5, np.inf], labels=list("XYZ")
    ).astype(str)
    inv["running"] = group.usage.cumsum()
    inv = inv.sort_values(
        ["date", "running", "product", "warehouse"], ascending=[True, False, True, True]
    )
    period = inv.groupby("date").running
    inv["share"] = period.cumsum() / period.transform("sum")
    inv["abc"] = np.select([inv.share <= 0.8, inv.share <= 0.95], ["A", "B"], "C")
    inv["forecast"] = group.demand.transform(lambda x: x.shift().rolling(3).mean())
    purchase = fact(buy, "supplier category price actual spend ppv")
    delivery = fact(buy, "supplier actual rejects lead ontime")
    delivery["score"] = 70 * delivery.ontime + 30 * delivery.actual / (
        delivery.actual + delivery.rejects
    )
    production = fact(prod, "unit planned actual material rejects waste production_cost")
    production["rejection_rate"] = production.rejects / (production.rejects + production.actual)
    production["material_variance"] = production.material - production.actual
    delivery["rejection_rate"] = delivery.rejects / (delivery.rejects + delivery.actual)
    purchase["spend_share"] = purchase.spend / purchase.groupby("date").spend.transform("sum")
    production["achievement"] = production.actual / production.planned
    production["yield_pct"] = production.actual / production.material
    sales = fact(f[f.category == "Finished"], "issued usage")
    return dict(
        FactInventorySnapshot=inv,
        FactInventoryMovement=moves,
        FactPurchase=purchase,
        FactSales=sales,
        FactProduction=production,
        FactSupplierDelivery=delivery,
        DimProduct=products[["product", "category", "cost"]],
        DimCategory=products[["category"]].drop_duplicates(),
        DimSupplier=buy[["supplier"]].drop_duplicates(),
        DimWarehouse=f[["warehouse"]].drop_duplicates(),
        DimManufacturingUnit=f[["unit"]].drop_duplicates(),
    )
