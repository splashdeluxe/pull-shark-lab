import sys, unittest
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from cron_parse import next_run, parse

class CronTests(unittest.TestCase):
    def test_daily_time(self):
        after = datetime(2026, 12, 10, 8, 0)
        self.assertEqual(next_run("24 10 * * *", after), datetime(2026, 12, 10, 10, 24))
        self.assertEqual(next_run("24 10 * * *", datetime(2026, 12, 10, 10, 24)), datetime(2026, 12, 11, 10, 24))
    def test_weekday_only(self):
        # 2026-12-10 is a Thursday; the next Monday 09:00 is 2026-12-14.
        self.assertEqual(next_run("0 9 * * 1", datetime(2026, 12, 10, 12, 0)), datetime(2026, 12, 14, 9, 0))
    def test_steps_and_ranges(self):
        self.assertEqual(next_run("*/30 9-10 * * *", datetime(2026, 12, 10, 9, 10)), datetime(2026, 12, 10, 9, 30))
    def test_monthly(self):
        self.assertEqual(next_run("0 0 1 * *", datetime(2026, 12, 10)), datetime(2027, 1, 1, 0, 0))
    def test_bad_expression(self):
        with self.assertRaises(ValueError):
            parse("0 9 * *")

if __name__ == "__main__":
    unittest.main()
