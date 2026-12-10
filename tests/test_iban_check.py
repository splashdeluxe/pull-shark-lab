import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from iban_check import format_iban, validate_iban

class IbanTests(unittest.TestCase):
    def test_known_good_ibans(self):
        self.assertEqual(validate_iban("DE89 3704 0044 0532 0130 00"), (True, "ok"))
        self.assertEqual(validate_iban("GB29 NWBK 6016 1331 9268 19"), (True, "ok"))
    def test_checksum_catches_a_typo(self):
        self.assertFalse(validate_iban("DE89 3704 0044 0532 0130 01")[0])
    def test_wrong_length_for_country(self):
        ok, reason = validate_iban("DE89 3704 0044 0532 0130")
        self.assertFalse(ok)
        self.assertIn("length", reason)
    def test_format_groups_of_four(self):
        self.assertEqual(format_iban("DE89370400440532013000"), "DE89 3704 0044 0532 0130 00")

if __name__ == "__main__":
    unittest.main()
