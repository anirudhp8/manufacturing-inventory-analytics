"""Rolling one-month forecasts evaluated over the last six periods."""

import numpy as np
import pandas as pd


def compare(f):
    f = f.sort_values("date").copy()
    series = f.groupby(["product", "warehouse"]).demand
    f["naive"] = series.shift()
    f["smoothing"] = series.transform(lambda s: s.shift().ewm(alpha=0.35, adjust=False).mean())
    test = f[f.date.isin(sorted(f.date.unique())[-6:])]
    metrics = []
    for model in ["naive", "forecast", "smoothing"]:
        errors = test[model] - test.demand
        metrics.append(dict(model=model, mae=errors.abs().mean(), rmse=np.sqrt((errors**2).mean())))
    return pd.DataFrame(metrics)


if __name__ == "__main__":
    compare(pd.read_csv("output/FactInventorySnapshot.csv")).to_csv(
        "output/accuracy.csv", index=False
    )
