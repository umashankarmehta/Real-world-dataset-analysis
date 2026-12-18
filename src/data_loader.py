import pandas as pd
from pathlib import Path

REQUIRED_COLUMNS = [
    "order_id", "order_date", "region", "category", "product",
    "units_sold", "unit_price", "discount", "sales_channel", "customer_rating"
]

def load_dataset(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    df = pd.read_csv(path)
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required CSV columns: {missing}")
    return df[REQUIRED_COLUMNS].copy()
