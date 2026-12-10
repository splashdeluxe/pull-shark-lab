import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from duration_parse import format_duration, parse_duration

class DurationTests(unittest.TestCase):
    def test_parse_compound(self):
        self.assertEqual(parse_duration("1h30m"), 5400)
        self.assertEqual(parse_duration("2d 4h"), 187200)
        self.assertEqual(parse_duration("90s"), 90)
        self.assertEqual(parse_duration("1.5h"), 5400)
    def test_format(self):
        self.assertEqual(format_duration(5400), "1h30m")
        self.assertEqual(format_duration(187200), "2d4h")
        self.assertEqual(format_duration(0), "0s")
    def test_round_trip(self):
        self.assertEqual(format_duration(parse_duration("3d2h15m10s")), "3d2h15m10s")
    def test_invalid(self):
        for bad in ["", "10x", "h30", "ten minutes"]:
            with self.assertRaises(ValueError):
                parse_duration(bad)

if __name__ == "__main__":
    unittest.main()
