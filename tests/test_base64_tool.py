import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from base64_tool import decode_text, encode_text, is_base64

class Base64Tests(unittest.TestCase):
    def test_round_trip(self):
        self.assertEqual(encode_text("hello world"), "aGVsbG8gd29ybGQ=")
        self.assertEqual(decode_text("aGVsbG8gd29ybGQ="), "hello world")
    def test_unicode_round_trip(self):
        self.assertEqual(decode_text(encode_text("Grüße!")), "Grüße!")
    def test_urlsafe_alphabet(self):
        self.assertNotIn("+", encode_text("\xfb\xff", urlsafe=True))
        self.assertEqual(decode_text(encode_text("a?b&c", urlsafe=True), urlsafe=True), "a?b&c")
    def test_is_base64(self):
        self.assertTrue(is_base64("aGVsbG8="))
        self.assertFalse(is_base64("not base64!"))
        self.assertFalse(is_base64("aGVsbG8"))  # bad padding

if __name__ == "__main__":
    unittest.main()
