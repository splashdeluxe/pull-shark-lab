import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from epoch_convert import from_epoch, to_epoch

class EpochTests(unittest.TestCase):
    def test_epoch_zero(self):
        self.assertEqual(from_epoch(0), "1970-01-01T00:00:00+00:00")
        self.assertEqual(to_epoch("1970-01-01T00:00:00Z"), 0)
    def test_round_trip(self):
        self.assertEqual(to_epoch(from_epoch(1796889600)), 1796889600)
    def test_naive_input_is_treated_as_utc(self):
        self.assertEqual(to_epoch("1970-01-01T01:00:00"), 3600)
    def test_offset_input(self):
        self.assertEqual(to_epoch("1970-01-01T03:00:00+02:00"), 3600)

if __name__ == "__main__":
    unittest.main()
