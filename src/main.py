from .config import DATA_FILE, PROCESSED_DIR, REPORT_DIR, CHART_DIR
from .data_loader import load_dataset
from .cleaning import clean_dataset
from .analysis import build_analysis_tables, make_summary
from .visualization import save_charts

def main():
    print("Loading dataset...")
    raw = load_dataset(DATA_FILE)
    print(f"Original shape: {raw.shape}")
    print("\nMissing values before cleaning:\n", raw.isna().sum())
    cleaned, cleaning_stats = clean_dataset(raw)
    tables = build_analysis_tables(cleaned)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(PROCESSED_DIR / "cleaned_retail_sales.csv", index=False)

    summary = make_summary(cleaned, tables, cleaning_stats)
    (REPORT_DIR / "data_analysis_summary.txt").write_text(summary, encoding="utf-8")

    # Export useful group-by and correlation results to one Excel workbook.
    excel_path = REPORT_DIR / "analysis_tables.xlsx"
    with __import__("pandas").ExcelWriter(excel_path, engine="openpyxl") as writer:
        for name, table in tables.items():
            table.to_excel(writer, sheet_name=name[:31], index=False)

    chart_paths = save_charts(cleaned, tables, CHART_DIR)
    print("\nREGION SUMMARY\n", tables["region_summary"].to_string(index=False))
    print("\nCATEGORY SUMMARY\n", tables["category_summary"].to_string(index=False))
    print("\nCORRELATION MATRIX\n", tables["correlation_matrix"].round(2))
    print("\n" + summary)
    print("Generated files:")
    print(f"- {PROCESSED_DIR / 'cleaned_retail_sales.csv'}")
    print(f"- {REPORT_DIR / 'data_analysis_summary.txt'}")
    print(f"- {excel_path}")
    for path in chart_paths:
        print(f"- {path}")
    print("\nAnalysis completed successfully.")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nERROR: {error}")
        raise
