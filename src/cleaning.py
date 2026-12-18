import pandas as pd
from .config import MISSING_NUMERIC_STRATEGY

NUMERIC_COLUMNS = ["units_sold", "unit_price", "discount", "customer_rating"]
CATEGORICAL_COLUMNS = ["region", "category", "product", "sales_channel"]
ESSENTIAL_COLUMNS = ["order_id", "order_date", "region", "category", "product"]

def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    data = df.copy()
    before_rows = len(data)
    missing_before = data.isna().sum().to_dict()

    data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
    for col in NUMERIC_COLUMNS:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    # Invalid domain values are treated as missing.
    data.loc[data["units_sold"] < 0, "units_sold"] = pd.NA
    data.loc[data["unit_price"] < 0, "unit_price"] = pd.NA
    data.loc[~data["discount"].between(0, 1), "discount"] = pd.NA
    data.loc[~data["customer_rating"].between(1, 5), "customer_rating"] = pd.NA

    data["order_id"] = data["order_id"].astype("string").str.strip()
    data = data.dropna(subset=ESSENTIAL_COLUMNS)
    data = data[data["order_id"] != ""]
    duplicates_removed = int(data.duplicated(subset=["order_id"]).sum())
    data = data.drop_duplicates(subset=["order_id"], keep="first").copy()

    strategy = MISSING_NUMERIC_STRATEGY
    if strategy not in {"median", "mean", "zero"}:
        raise ValueError("MISSING_NUMERIC_STRATEGY must be median, mean, or zero.")
    for col in NUMERIC_COLUMNS:
        if data[col].isna().any():
            if strategy == "median":
                fill = data[col].median()
            elif strategy == "mean":
                fill = data[col].mean()
            else:
                fill = 0
            data[col] = data[col].fillna(0 if pd.isna(fill) else fill)

    for col in CATEGORICAL_COLUMNS:
        data[col] = data[col].astype("string").str.strip()
        if data[col].isna().any():
            mode = data[col].mode(dropna=True)
            data[col] = data[col].fillna(mode.iloc[0] if not mode.empty else "Unknown")

    data["units_sold"] = data["units_sold"].astype(int)
    data["unit_price"] = data["unit_price"].astype(float)
    data["discount"] = data["discount"].astype(float)
    data["customer_rating"] = data["customer_rating"].astype(float)
    data["gross_sales"] = data["units_sold"] * data["unit_price"]
    data["net_sales"] = data["gross_sales"] * (1 - data["discount"])
    data["month"] = data["order_date"].dt.to_period("M").astype(str)

    stats = {
        "rows_before": before_rows,
        "rows_after": len(data),
        "duplicates_removed": duplicates_removed,
        "missing_before": missing_before,
        "missing_after": data.isna().sum().to_dict(),
        "numeric_imputation": strategy,
    }
    return data.reset_index(drop=True), stats
