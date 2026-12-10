import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from email_check import validate

class EmailTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate("nils.effmert+tag@sub.example.co.uk"), (True, "ok"))
    def test_missing_at_and_double_at(self):
        self.assertFalse(validate("nils.example.com")[0])
        self.assertFalse(validate("a@@example.com")[0])
    def test_dot_rules(self):
        self.assertFalse(validate(".nils@example.com")[0])
        self.assertFalse(validate("ni..ls@example.com")[0])
        self.assertFalse(validate("nils@example..com")[0])
    def test_domain_needs_a_tld(self):
        self.assertFalse(validate("nils@localhost")[0])
        self.assertFalse(validate("nils@example.c")[0])
    def test_spaces_rejected(self):
        self.assertFalse(validate("nils effmert@example.com")[0])

if __name__ == "__main__":
    unittest.main()
