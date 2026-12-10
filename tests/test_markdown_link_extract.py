import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from markdown_link_extract import extract_links

class LinkExtractTests(unittest.TestCase):
    def test_links_and_images(self):
        md = "See [the guide](https://example.com/guide) and ![logo](logo.png)."
        links = extract_links(md)
        self.assertEqual(len(links), 2)
        self.assertEqual(links[0], {"text": "the guide", "url": "https://example.com/guide", "image": False})
        self.assertTrue(links[1]["image"])
    def test_code_fences_are_skipped(self):
        md = "[real](https://example.com)\n\n```\n[fake](https://example.com/fake)\n```\n"
        self.assertEqual([l["url"] for l in extract_links(md)], ["https://example.com"])
    def test_titled_link(self):
        links = extract_links('[x](https://example.com "Title")')
        self.assertEqual(links[0]["url"], "https://example.com")
    def test_no_links(self):
        self.assertEqual(extract_links("plain text"), [])

if __name__ == "__main__":
    unittest.main()
