import pandas as pd


def sheets(t):
    f = next(iter(t.values()))
    return {
        "Inventory": f[f.date == f.date.max()],
        **{
            k: v
            for k, v in t.items()
            if k in ["FactProduction", "FactPurchase", "FactSupplierDelivery", "FactSales"]
        },
    }


def report(t, target):
    pages = sheets(t)
    with pd.ExcelWriter(
        target,
        engine="xlsxwriter",
        engine_kwargs={"options": {"strings_to_urls": False, "strings_to_formulas": False}},
    ) as w:
        b = w.book
        head = b.add_format({"bold": True, "bg_color": "#123251", "font_color": "white"})
        money = b.add_format(
            {"num_format": ('"GBP" ' if "Simulated Prices" in pages else '"INR" ') + "#,##0.00"}
        )
        pct = b.add_format({"num_format": "0.0%"})
        summary = b.add_worksheet("Executive Summary")
        summary.set_column("A:B", 32)
        summary.write_row(0, 0, ["Review area", "Rows"], head)
        for i, (name, f) in enumerate(pages.items(), 1):
            f.to_excel(w, sheet_name=name, index=False)
            ws = w.sheets[name]
            n = len(f)
            ws.freeze_panes(1, 1)
            ws.autofilter(0, 0, max(1, n), len(f.columns) - 1)
            summary.write(i, 0, name)
            summary.write_formula(i, 1, f"=COUNTA('{name}'!A2:A{max(2, n + 1)})", None, n)
            for j, c in enumerate(f):
                fmt = (
                    money
                    if c in "invoice exposure value spend production_cost gbp outstanding".split()
                    else pct
                    if c in "matched change achievement yield_pct utilization".split()
                    else None
                )
                ws.set_column(j, j, 21, fmt)
                ws.write(0, j, c, head)
                if c in ["exposure", "reorder", "change", "rejects", "alert"] and n:
                    ws.conditional_format(1, j, n, j, {"type": "data_bar", "bar_color": "#e38442"})
        anchor = next(iter(pages))
        first = pages[anchor]
        measure = next(x for x in ["exposure", "value", "gbp"] if x in first)
        if measure == "gbp":
            summary.write("A14", "Simulated quotes only")
        from xlsxwriter.utility import xl_col_to_name

        col = xl_col_to_name(first.columns.get_loc(measure))
        cells = f"'{anchor}'!{col}2:{col}{len(first) + 1}"
        ids = f"'{anchor}'!A2:A{len(first) + 1}"
        for r, (label, formula, result) in enumerate(
            [
                (
                    "Positive " + measure,
                    f'=SUMIFS({cells},{cells},">0")',
                    first[measure].clip(lower=0).sum(),
                ),
                ("Positive rows", f'=COUNTIFS({cells},">0")', int((first[measure] > 0).sum())),
                (
                    "First key amount",
                    f"=IFERROR(INDEX({cells},MATCH(INDEX({ids},1),{ids},0)),0)",
                    first[measure].iloc[0],
                ),
            ],
            14,
        ):
            summary.write(r, 0, label)
            summary.write_formula(r, 1, formula, money if r != 15 else None, float(result))
        summary.data_validation("B12", {"validate": "list", "source": ["Pending", "Reviewed"]})
        summary.write("A12", "Review status")
        chart = b.add_chart({"type": "bar"})
        chart.add_series(
            {
                "categories": ["Executive Summary", 1, 0, len(pages), 0],
                "values": ["Executive Summary", 1, 1, len(pages), 1],
                "fill": {"color": "#007e79"},
            }
        )
        chart.set_title({"name": "Rows by worksheet"})
        summary.insert_chart("D2", chart)
