import sqlite3
from datetime import datetime
from io import BytesIO
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

pages = """Executive Overview|FactInventorySnapshot|value closing short reorder|date:value:line|warehouse:value:bar
Inventory Analysis|FactInventorySnapshot|value turnover dio cover|date:demand forecast:line|speed:value:bar
ABC and XYZ Classification|FactInventorySnapshot|value usage|product:running:pareto|abc:xyz:matrix
Inventory Ageing|FactInventorySnapshot|value age excess|speed:value:bar|age:closing:bar
Procurement Analysis|FactPurchase|spend ppv price|category:spend:bar|date:price:trend
Supplier Performance|FactSupplierDelivery|score ontime lead rejects|supplier:score:mean|supplier:rejects:bar
Production Analysis|FactProduction|planned actual achievement rejects production_cost|date:planned actual:line|unit:waste:bar
Warehouse Analysis|FactInventorySnapshot|value utilization closing|warehouse:value:bar|warehouse:utilization:mean
Reorder Recommendations|FactInventorySnapshot|reorder safety excess|category:reorder:bar|warehouse:short:bar""".splitlines()
st.set_page_config(page_title="Plant operations", layout="wide")
db = Path("output/analysis.db")
if not db.exists():
    st.warning("Run setup.ps1 first to create the local database.")
    st.stop()


@st.cache_data(show_spinner="Reading local data…")
def read(table, stamp):
    with sqlite3.connect(db) as conn:
        return pd.read_sql("SELECT * FROM " + table, conn)


def reset():
    st.session_state.epoch = st.session_state.get("epoch", 0) + 1


epoch = str(st.session_state.get("epoch", 0))
stamp = db.stat().st_mtime
st.sidebar.markdown("### Plant operations")
names = [x.split("|")[0] for x in pages]
page = st.sidebar.radio("Workspace", names)
_, table, keys, *charts = pages[names.index(page)].split("|")
st.sidebar.button("Reset filters", on_click=reset)
st.sidebar.button("Refresh data", on_click=read.clear)
st.caption(
    "ANALYTICS   /   SYNTHETIC   /   INR   •   Refreshed "
    + datetime.fromtimestamp(stamp).strftime("%d %b %Y · %H:%M")
)
st.markdown(
    """<style>
.block-container{padding-top:3.4rem}
[data-testid="stMetric"]{border-top:3px solid #087972;background:#f6fafb}
[data-testid="stMetricValue"]{font-size:clamp(1.05rem,1.7vw,1.9rem);font-variant-numeric:tabular-nums}
[data-testid="stSidebar"] h3{color:#006c66}
</style>""",
    unsafe_allow_html=True,
)
st.title(page)
try:
    f = read(table, stamp)
except (sqlite3.Error, pd.errors.DatabaseError):
    st.error("Database unavailable. Rerun the pipeline.")
    st.stop()
if "date" in f and len(f):
    dates = pd.to_datetime(f.date)
    span = (dates.min().date(), dates.max().date())
    selected = st.sidebar.date_input("Period", span, key="period" + epoch)
    if len(selected) == 2 and selected != span:
        f = f[dates.between(*map(pd.Timestamp, selected))]
for c in "vendor warehouse category status payment rating availability unit abc xyz speed supplier".split():
    if c in f and not (c == "supplier" and "vendor" in f):
        values = st.sidebar.multiselect(c.title(), sorted(f[c].dropna().unique()), key=c + epoch)
        if values:
            f = f[f[c].isin(values)]
search = st.sidebar.text_input("Search · product ID", key="search" + epoch)
if search:
    cols = [c for c in ["number", "po", "title", "upc", "product", "line"] if c in f]
    if cols:
        f = f[
            f[cols]
            .astype(str)
            .apply(lambda s: s.str.contains(search, case=False, regex=False))
            .any(axis=1)
        ]
if page == "Reorder Recommendations":
    f = f[f.date == f.date.max()]
    f = f[f.reorder > 0]
if f.empty:
    st.warning("No rows to display. Reset filters or run the collection first.")
    st.stop()
current = f[f.date == f.date.max()] if table == "FactInventorySnapshot" else f
if table == "FactInventorySnapshot":
    st.caption(
        "Cards and cross sections use "
        + str(current.date.max())
        + "  ·  Trends use all selected months"
    )
labels = {
    "matched": "Match rate",
    "invoice": "Invoice value",
    "purchase": "Purchase value",
    "exceptions": "Exceptions",
    "rate_gap": "Net gap · paise",
    "qty_gap": "Excess units",
    "value": "Stock value",
    "short": "Stockout rows",
    "reorder": "Reorder units",
    "cover": "Coverage · days",
    "age": "Inactivity · days",
    "lead": "Lead time · days",
    "ontime": "On time",
    "upc": "Products",
    "gbp": "Mean price",
    "change": "Mean change",
    "alert": "Alerts",
    "stock": "Stock · latest date",
    "score": "Mean score",
    "achievement": "Mean attainment",
    "ppv": "Price variance",
    "dio": "Days outstanding",
    "turnover": "Annual turns",
    "count": "Items collected",
}


def metric(k):
    x = current[k]
    if k == "upc":
        return f"{x.nunique():,}"
    if k == "stock":
        x = current.loc[current.date == current.date.max(), k]
    mean = (
        k
        in "matched turnover dio cover age price score ontime lead achievement utilization gbp change".split()
    )
    v = x.mean() if mean else x.sum(min_count=1)
    if pd.isna(v):
        return "—"
    if k in "matched ontime achievement utilization change".split():
        return f"{v:.1%}"
    if k == "gbp":
        return f"£{v:,.2f}"
    if (
        k
        in "invoice purchase exposure outstanding value usage spend ppv price production_cost".split()
    ):
        return f"₹{v:,.2f}"
    return f"{v:,.2f}" if mean else f"{v:,.0f}"


metrics = {labels.get(k, k.replace("_", " ").title()): metric(k) for k in keys.split()}
if page == "Reorder Recommendations":
    st.caption("Only products at or below the reorder point in the final selected month are shown.")
width = 4 if len(metrics) > 6 else 3 if len(metrics) in (3, 5, 6) else len(metrics)
for j, (label, value) in enumerate(metrics.items()):
    if j % width == 0:
        cards = st.columns(width)
    cards[j % width].metric(label, value, border=True)
for cell, chart in zip(st.columns(len(charts)), charts):
    x, ys, style = chart.split(":")
    y = ys.split()
    data = f.copy() if x == "date" else current.copy()
    if x == "warehouse" and data[x].isna().any():
        data[x] = data[x].astype("Int64").astype("string").fillna("Unknown")
    label = (
        "Rows"
        if style == "count"
        else " / ".join(labels.get(k, k.replace("_", " ").capitalize()) for k in y)
    )
    if style in ("mean", "trend") and not label.startswith("Mean"):
        label = "Mean " + label.lower()
    title = label + " by " + x
    if style == "pareto":
        title = "Cumulative usage by SKU rank"
    if style == "matrix":
        title = "Stock positions by class"
    if x == "timestamp":
        data[x] = data[x].astype(str).str[:19]

    if x == "date" and "forecast" in y:
        data = data.dropna(subset=["forecast"])
    if style == "matrix":
        fig = px.imshow(
            pd.crosstab(data.abc, data.xyz), text_auto=True, color_continuous_scale="Teal"
        )
    elif style == "box":
        fig = px.box(data, x=x, y=y[0])
    else:
        grouped = (
            data.groupby(x)[y]
            .agg({"mean": "mean", "trend": "mean", "count": "count"}.get(style, "sum"))
            .reset_index()
        )
        if style == "pareto":
            grouped = grouped.sort_values(y[0], ascending=False)
            grouped["Cumulative share"] = grouped.running.cumsum() / grouped.running.sum()
            fig = px.line(
                grouped.reset_index(drop=True), y="Cumulative share", hover_data=["product"]
            )
        elif style in ["line", "trend"]:
            fig = px.line(grouped, x=x, y=y)
        else:
            if len(grouped) > 15:
                title += " · top 15"
            grouped = grouped.nlargest(15, y[0])
            grouped[x] = grouped[x].astype(str)
            fig = px.bar(grouped, x=x, y=y, barmode="group")
    if style == "pareto" or y[0] in ("utilization", "change"):
        fig.update_yaxes(tickformat=".0%")
    if y[0] in ("value", "invoice", "exposure", "outstanding", "spend", "price", "purchase"):
        fig.update_yaxes(tickprefix="₹")
    if y[0] == "gbp":
        fig.update_yaxes(tickprefix="£")
    fig.update_layout(
        font_size=12,
        title_font_size=15,
        legend_orientation="h",
        title=title,
        height=345,
        margin=dict(t=55, l=10, r=10, b=20),
        legend_title_text="",
        yaxis_title="",
        xaxis_title="",
    )
    cell.plotly_chart(fig, width="stretch")
st.subheader(f"Detail   ·   {len(f):,} rows")
st.dataframe(f.head(1000).dropna(axis=1, how="all"), hide_index=True)
st.caption("Preview limited to 1,000 rows. Downloads include the full selection.")
download = f.copy()
for col in download.select_dtypes(include=["object", "string"]):
    download[col] = download[col].str.replace(r"^([=+@\-\t\r])", r"'\1", regex=True)
st.download_button(
    "Download CSV",
    download.to_csv(index=False).encode("utf-8-sig"),
    "manufacturing-inventory-analytics.csv",
    mime="text/csv",
    on_click="ignore",
)
if st.button("Prepare Excel"):
    buffer = BytesIO()
    with pd.ExcelWriter(
        buffer,
        engine="xlsxwriter",
        engine_kwargs={"options": {"strings_to_formulas": False, "strings_to_urls": False}},
    ) as w:
        f.to_excel(w, index=False)
    st.download_button(
        "Download Excel",
        buffer.getvalue(),
        "manufacturing-inventory-analytics.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        on_click="ignore",
    )

st.caption(page + " · End of selection")
