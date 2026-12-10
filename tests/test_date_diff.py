import sys, unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from date_diff import add_days, business_days_between, days_between, parse_date

class DateDiffTests(unittest.TestCase):
    def test_days_between(self):
        self.assertEqual(days_between(date(2026, 12, 10), date(2027, 1, 10)), 31)
        self.assertEqual(days_between(date(2027, 1, 10), date(2026, 12, 10)), -31)
    def test_add_days_crosses_year(self):
        self.assertEqual(add_days(date(2026, 12, 30), 5), date(2027, 1, 4))
    def test_business_days_skip_weekend(self):
        # Mon 2026-12-07 to Fri 2026-12-11 is 4 business days in (start, end].
        self.assertEqual(business_days_between(date(2026, 12, 7), date(2026, 12, 11)), 4)
        # Fri to the following Mon counts only the Monday.
        self.assertEqual(business_days_between(date(2026, 12, 11), date(2026, 12, 14)), 1)
        self.assertEqual(business_days_between(date(2026, 12, 11), date(2026, 12, 7)), -4)
    def test_parse(self):
        self.assertEqual(parse_date(" 2026-12-10 "), date(2026, 12, 10))

if __name__ == "__main__":
    unittest.main()
