import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from roman import from_roman, to_roman

class RomanTests(unittest.TestCase):
    def test_to_roman(self):
        self.assertEqual(to_roman(2026), "MMXXVI")
        self.assertEqual(to_roman(4), "IV")
        self.assertEqual(to_roman(944), "CMXLIV")
    def test_from_roman(self):
        self.assertEqual(from_roman("MMXXVI"), 2026)
        self.assertEqual(from_roman("ix"), 9)
    def test_round_trip(self):
        for n in (1, 39, 388, 1999, 3999):
            self.assertEqual(from_roman(to_roman(n)), n)
    def test_rejects_non_canonical_and_out_of_range(self):
        for bad in ("IIII", "VV", "", "ABC"):
            with self.assertRaises(ValueError):
                from_roman(bad)
        with self.assertRaises(ValueError):
            to_roman(4000)

if __name__ == "__main__":
    unittest.main()
