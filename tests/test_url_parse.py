import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from url_parse import build_query, parse

class UrlParseTests(unittest.TestCase):
    def test_full_url(self):
        p = parse("https://example.com:8443/jobs?q=pm&loc=berlin#top")
        self.assertEqual(p["scheme"], "https")
        self.assertEqual(p["host"], "example.com")
        self.assertEqual(p["port"], 8443)
        self.assertEqual(p["path"], "/jobs")
        self.assertEqual(p["query"], {"q": "pm", "loc": "berlin"})
        self.assertEqual(p["fragment"], "top")
    def test_defaults(self):
        p = parse("https://example.com/jobs")
        self.assertIsNone(p["port"])
        self.assertEqual(p["query"], {})
    def test_build_query_round_trip(self):
        self.assertEqual(build_query({"q": "a b", "page": 2}), "q=a+b&page=2")
        self.assertEqual(build_query({"tag": ["a", "b"]}), "tag=a&tag=b")

if __name__ == "__main__":
    unittest.main()
