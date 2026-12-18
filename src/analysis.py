import pandas as pd
from .config import HIGH_VALUE_THRESHOLD, TOP_N

def build_analysis_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    # Filtering and sorting examples.
    high_value = df[df["net_sales"] >= HIGH_VALUE_THRESHOLD].sort_values("net_sales", ascending=False)
    top_transactions = df.nlargest(TOP_N, "net_sales")
    region_summary = df.groupby("region", as_index=False).agg(
        orders=("order_id", "count"),
        units_sold=("units_sold", "sum"),
        net_sales=("net_sales", "sum"),
        average_rating=("customer_rating", "mean"),
    ).sort_values("net_sales", ascending=False)
    category_summary = df.groupby("category", as_index=False).agg(
        orders=("order_id", "count"),
        units_sold=("units_sold", "sum"),
        net_sales=("net_sales", "sum"),
    ).sort_values("net_sales", ascending=False)
    channel_summary = df.groupby("sales_channel", as_index=False).agg(
        orders=("order_id", "count"),
        net_sales=("net_sales", "sum"),
        average_order_value=("net_sales", "mean"),
    ).sort_values("net_sales", ascending=False)
    monthly_summary = df.groupby("month", as_index=False).agg(
        orders=("order_id", "count"), net_sales=("net_sales", "sum")
    ).sort_values("month")
    correlations = df[["units_sold", "unit_price", "discount", "customer_rating", "gross_sales", "net_sales"]].corr()
    return {
        "high_value_transactions": high_value,
        "top_transactions": top_transactions,
        "region_summary": region_summary,
        "category_summary": category_summary,
        "channel_summary": channel_summary,
        "monthly_summary": monthly_summary,
        "correlation_matrix": correlations,
    }

def make_summary(df: pd.DataFrame, tables: dict, cleaning: dict) -> str:
    total_sales = df["net_sales"].sum()
    avg_order = df["net_sales"].mean()
    best_region = tables["region_summary"].iloc[0]
    best_category = tables["category_summary"].iloc[0]
    best_channel = tables["channel_summary"].iloc[0]
    best_month = tables["monthly_summary"].sort_values("net_sales", ascending=False).iloc[0]
    rating = df["customer_rating"].mean()
    lines = [
        "WEEK 2 — REAL-WORLD DATASET ANALYSIS SUMMARY",
        "=" * 48,
        f"Transactions analyzed: {len(df)}",
        f"Total net sales: {total_sales:,.2f}",
        f"Average net sales per transaction: {avg_order:,.2f}",
        f"Average customer rating: {rating:.2f}/5",
        "",
        "KEY FINDINGS",
        "-" * 12,
        f"Highest-sales region: {best_region['region']} ({best_region['net_sales']:,.2f})",
        f"Highest-sales category: {best_category['category']} ({best_category['net_sales']:,.2f})",
        f"Leading sales channel: {best_channel['sales_channel']} ({best_channel['net_sales']:,.2f})",
        f"Best sales month: {best_month['month']} ({best_month['net_sales']:,.2f})",
        f"High-value transactions (>= configured threshold): {len(tables['high_value_transactions'])}",
        "",
        "DATA QUALITY",
        "-" * 12,
        f"Rows before cleaning: {cleaning['rows_before']}",
        f"Rows after cleaning: {cleaning['rows_after']}",
        f"Duplicate transaction IDs removed: {cleaning['duplicates_removed']}",
        f"Numeric missing-value strategy: {cleaning['numeric_imputation']}",
        "Missing values before cleaning:",
    ]
    lines.extend(f"  {key}: {value}" for key, value in cleaning["missing_before"].items())
    lines += ["", "INTERPRETATION", "-" * 13,
              "Use the region, category, channel, and monthly summary tables to compare performance.",
              "The correlation matrix measures linear association, not proof of causation.",
              "These records are synthetic practice data and should not be presented as actual company results."]
    return "\n".join(lines) + "\n"
