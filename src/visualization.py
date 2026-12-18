from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from .config import CHART_DPI

def save_charts(df: pd.DataFrame, tables: dict, output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []

    monthly = tables["monthly_summary"]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly["month"], monthly["net_sales"], marker="o")
    ax.set_title("Monthly Net Sales")
    ax.set_xlabel("Month")
    ax.set_ylabel("Net sales")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    p = output_dir / "monthly_sales.png"
    fig.savefig(p, dpi=CHART_DPI)
    plt.close(fig); paths.append(p)

    for table_name, column, title, filename in [
        ("region_summary", "region", "Net Sales by Region", "sales_by_region.png"),
        ("category_summary", "category", "Net Sales by Category", "sales_by_category.png"),
    ]:
        table = tables[table_name]
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.bar(table[column], table["net_sales"])
        ax.set_title(title); ax.set_xlabel(column.title()); ax.set_ylabel("Net sales")
        fig.tight_layout()
        p = output_dir / filename
        fig.savefig(p, dpi=CHART_DPI)
        plt.close(fig); paths.append(p)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(df["units_sold"], df["net_sales"], alpha=0.75)
    ax.set_title("Units Sold vs Net Sales")
    ax.set_xlabel("Units sold"); ax.set_ylabel("Net sales")
    fig.tight_layout()
    p = output_dir / "units_vs_net_sales.png"
    fig.savefig(p, dpi=CHART_DPI)
    plt.close(fig); paths.append(p)

    corr = tables["correlation_matrix"]
    fig, ax = plt.subplots(figsize=(8, 6))
    image = ax.imshow(corr, vmin=-1, vmax=1, aspect="auto")
    ax.set_xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.index)), corr.index)
    ax.set_title("Correlation Heatmap")
    fig.colorbar(image, ax=ax, label="Correlation")
    fig.tight_layout()
    p = output_dir / "correlation_heatmap.png"
    fig.savefig(p, dpi=CHART_DPI)
    plt.close(fig); paths.append(p)
    return paths
