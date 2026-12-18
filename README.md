# Week 2 — Real-World Dataset Analysis Using Python

A complete, reproducible data-analysis project using a realistic retail sales dataset. It imports CSV data, checks data quality, handles missing values and duplicates, filters/sorts/groups/aggregates records, studies numeric relationships, creates charts, and writes a plain-English summary.

## 1. Project structure

```text
real_world_dataset_analysis/
├── data/
│   ├── raw/
│   │   └── retail_sales.csv
│   └── processed/
│       └── .gitkeep
├── outputs/
│   ├── charts/
│   │   └── .gitkeep
│   └── reports/
│       └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   └── main.py
├── tests/
│   └── test_project.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 2. Requirements
- Python 3.10+
- VS Code or Google Colab
- Internet connection for initial package installation

## 3. Setup in VS Code (Windows)
Open this folder in VS Code, then open Terminal.

```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m src.main
```

If PowerShell activation is blocked, you can skip activation and use the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.main
```

Run tests:

```powershell
python -m unittest discover -s tests -v
```

## 4. Run in Google Colab
Upload and extract the ZIP into Colab, then:

```python
%cd /content/real_world_dataset_analysis
!pip install -r requirements.txt
!python -m src.main
```

The project uses a local CSV and does not require API keys.

## 5. Dataset description
The included `data/raw/retail_sales.csv` is a realistic practice dataset with transaction date, region, product category, units, unit price, discount, sales channel, and customer rating. It intentionally includes a few missing values and a duplicate transaction so the cleaning workflow can be demonstrated. It is synthetic practice data, not a claim about a real company.

Required columns:
`order_id, order_date, region, category, product, units_sold, unit_price, discount, sales_channel, customer_rating`

## 6. Data-cleaning approach
- Parse dates and convert numeric columns.
- Remove duplicate `order_id` records (keep first).
- Remove rows missing essential fields (`order_id`, `order_date`, `region`, `category`, `product`).
- Fill numeric missing values with column medians.
- Fill categorical missing values with the mode.
- Treat negative units/prices and ratings outside 1–5 as invalid/missing.
- Calculate `gross_sales = units_sold * unit_price` and `net_sales = gross_sales * (1 - discount)`.

This is a teaching example. For a real business dataset, decide whether to drop, impute, or investigate records based on the meaning of each field.

## 7. What the analysis does
- Filter high-value transactions and a chosen region.
- Sort transactions by net sales.
- Group and aggregate sales by region, category, and sales channel.
- Calculate descriptive statistics and correlations between numeric variables.
- Save charts and a written summary.

## 8. Output files
After running:
- `data/processed/cleaned_retail_sales.csv`
- `outputs/reports/data_analysis_summary.txt`
- `outputs/reports/analysis_tables.xlsx` (Excel workbook with summary tables)
- `outputs/charts/monthly_sales.png`
- `outputs/charts/sales_by_region.png`
- `outputs/charts/sales_by_category.png`
- `outputs/charts/units_vs_net_sales.png`
- `outputs/charts/correlation_heatmap.png`

## 9. Configuration (.env)
```env
DATA_FILE=data/raw/retail_sales.csv
OUTPUT_DIR=outputs
PROCESSED_DIR=data/processed
MISSING_NUMERIC_STRATEGY=median
HIGH_VALUE_THRESHOLD=1000
TOP_N=10
CHART_DPI=150
```

`MISSING_NUMERIC_STRATEGY` supports `median`, `mean`, or `zero`.

## 10. GitHub
```bash
git init
git add .
git commit -m "Week 2 real-world dataset analysis"
```

The `.gitignore` excludes `.venv`, caches, and generated outputs. Do not commit secrets. This project does not need secrets or API credentials.
