import unittest
import pandas as pd
from src.cleaning import clean_dataset
from src.analysis import build_analysis_tables

class TestWeek2Project(unittest.TestCase):
    def sample(self):
        return pd.DataFrame([
            {"order_id":"A1","order_date":"2025-01-01","region":"North","category":"Tech","product":"Mouse","units_sold":2,"unit_price":100,"discount":0.1,"sales_channel":"Online","customer_rating":4},
            {"order_id":"A2","order_date":"2025-01-02","region":"South","category":"Home","product":"Chair","units_sold":1,"unit_price":500,"discount":0,"sales_channel":"Store","customer_rating":5},
        ])

    def test_clean_and_calculate_sales(self):
        clean, stats = clean_dataset(self.sample())
        self.assertEqual(len(clean), 2)
        self.assertAlmostEqual(clean.loc[0, "net_sales"], 180)
        self.assertEqual(stats["rows_after"], 2)

    def test_grouping(self):
        clean, _ = clean_dataset(self.sample())
        tables = build_analysis_tables(clean)
        self.assertEqual(len(tables["region_summary"]), 2)
        self.assertIn("correlation_matrix", tables)

if __name__ == "__main__":
    unittest.main()
