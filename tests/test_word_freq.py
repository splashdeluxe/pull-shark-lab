import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from word_freq import top_words

class WordFreqTests(unittest.TestCase):
    def test_counts_and_orders(self):
        self.assertEqual(top_words("apple banana apple cherry banana apple", 2), [("apple", 3), ("banana", 2)])
    def test_case_insensitive_and_punctuation(self):
        self.assertEqual(top_words("Hello, hello! HELLO.", 1), [("hello", 3)])
    def test_stopwords_dropped_by_default(self):
        words = dict(top_words("the cat and the dog", 10))
        self.assertNotIn("the", words)
        self.assertEqual(words["cat"], 1)
    def test_stopwords_kept_when_asked(self):
        words = dict(top_words("the cat", 10, drop_stopwords=False))
        self.assertEqual(words["the"], 1)

if __name__ == "__main__":
    unittest.main()
