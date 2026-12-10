import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from slugify import slugify, unique_slug

class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("My Great Post!"), "my-great-post")
    def test_unicode_folds_to_ascii(self):
        self.assertEqual(slugify("Über den Wolken"), "uber-den-wolken")
    def test_max_len_has_no_trailing_dash(self):
        self.assertEqual(slugify("one two three four", max_len=8), "one-two")
    def test_unique_suffix(self):
        self.assertEqual(unique_slug("Hello", {"hello", "hello-2"}), "hello-3")
    def test_empty_becomes_untitled_when_uniqued(self):
        self.assertEqual(unique_slug("!!!", set()), "untitled")

if __name__ == "__main__":
    unittest.main()
