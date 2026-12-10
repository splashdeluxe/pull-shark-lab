import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from csv_column_stats import column_stats

class ColumnStatsTests(unittest.TestCase):
    def test_basic_stats(self):
        rows = [{"s": "10"}, {"s": "20"}, {"s": "30"}, {"s": "40"}]
        r = column_stats(rows, "s")
        self.assertEqual((r["count"], r["min"], r["max"], r["mean"], r["median"]), (4, 10.0, 40.0, 25.0, 25.0))
    def test_missing_and_non_numeric_are_counted(self):
        rows = [{"s": ""}, {"s": "n/a"}, {"s": "5"}]
        r = column_stats(rows, "s")
        self.assertEqual((r["count"], r["missing"], r["non_numeric"]), (1, 1, 1))
    def test_thousands_separators(self):
        self.assertEqual(column_stats([{"s": "1,500"}], "s")["max"], 1500.0)
    def test_no_values_has_no_stats(self):
        r = column_stats([{"s": ""}], "s")
        self.assertNotIn("min", r)

if __name__ == "__main__":
    unittest.main()
