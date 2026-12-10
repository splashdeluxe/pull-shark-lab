import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from luhn_check import check_digit, luhn_valid

class LuhnTests(unittest.TestCase):
    def test_standard_test_number(self):
        self.assertTrue(luhn_valid("4242 4242 4242 4242"))
        self.assertFalse(luhn_valid("4242 4242 4242 4241"))
    def test_check_digit_completes(self):
        self.assertEqual(check_digit("424242424242424"), 2)
        self.assertTrue(luhn_valid("7992739871" + str(check_digit("7992739871"))))
    def test_rejects_non_digits(self):
        with self.assertRaises(ValueError):
            luhn_valid("4242x")

if __name__ == "__main__":
    unittest.main()
