import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from text_diff import diff_lines, summarise

class TextDiffTests(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(summarise("a\nb\n", "a\nb\n"), {"added": 0, "removed": 0, "similarity": 1.0})
        self.assertEqual(diff_lines("a\n", "a\n"), [])
    def test_change_counts(self):
        s = summarise("one\ntwo\nthree\n", "one\nTWO\nthree\nfour\n")
        self.assertEqual(s["added"], 2)
        self.assertEqual(s["removed"], 1)
        self.assertLess(s["similarity"], 1.0)
    def test_headers_present(self):
        diff = diff_lines("x\n", "y\n", "old", "new")
        self.assertEqual(diff[0], "--- old")
        self.assertEqual(diff[1], "+++ new")

if __name__ == "__main__":
    unittest.main()
