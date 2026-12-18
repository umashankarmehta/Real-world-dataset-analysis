import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

def get_path(key: str, default: str) -> Path:
    value = Path(os.getenv(key, default))
    return value if value.is_absolute() else ROOT_DIR / value

DATA_FILE = get_path("DATA_FILE", "data/raw/retail_sales.csv")
OUTPUT_DIR = get_path("OUTPUT_DIR", "outputs")
PROCESSED_DIR = get_path("PROCESSED_DIR", "data/processed")
CHART_DIR = OUTPUT_DIR / "charts"
REPORT_DIR = OUTPUT_DIR / "reports"
MISSING_NUMERIC_STRATEGY = os.getenv("MISSING_NUMERIC_STRATEGY", "median").lower()
HIGH_VALUE_THRESHOLD = float(os.getenv("HIGH_VALUE_THRESHOLD", "1000"))
TOP_N = int(os.getenv("TOP_N", "10"))
CHART_DPI = int(os.getenv("CHART_DPI", "150"))
