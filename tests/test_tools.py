"""Tests for the pure functions in tools/.

Run: python3 -m unittest discover -s tests
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from achievement_progress import progress
from csv_dedupe import dedupe
from markdown_toc import slugify, toc
from streak import parse_dates, streaks
from text_stats import stats


class ProgressTests(unittest.TestCase):
    def test_mid_tier(self):
        p = progress(42, [2, 16, 128, 1024])
        self.assertEqual(p["reached"], 16)
        self.assertEqual(p["next"], 128)
        self.assertEqual(p["remaining"], 86)

    def test_top_tier(self):
        p = progress(2000, [2, 16, 128, 1024])
        self.assertIsNone(p["next"])
        self.assertEqual(p["percent"], 100.0)

    def test_below_first_tier(self):
        p = progress(1, [2, 16])
        self.assertEqual(p["reached"], 0)
        self.assertEqual(p["remaining"], 1)


class StreakTests(unittest.TestCase):
    def test_run_and_gap(self):
        days = parse_dates(["2026-12-03", "2026-12-01", "2026-12-02", "2026-12-05"])
        self.assertEqual(streaks(days), (3, 1))

    def test_empty(self):
        self.assertEqual(streaks([]), (0, 0))


class DedupeTests(unittest.TestCase):
    def test_key_column(self):
        rows = [
            {"company": "Acme", "role": "PM"},
            {"company": "Acme", "role": "PM (repost)"},
            {"company": "Beta", "role": "PM"},
        ]
        self.assertEqual(len(dedupe(rows, "company")), 2)

    def test_whole_row(self):
        rows = [{"a": "1"}, {"a": "1"}, {"a": "2"}]
        self.assertEqual(len(dedupe(rows, None)), 2)


class TocTests(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_skips_fences_and_deep_headings(self):
        md = "# Title\n\n```\n# not a heading\n```\n\n## Section One\n\n#### Too deep\n"
        self.assertEqual(toc(md), ["- [Title](#title)", "  - [Section One](#section-one)"])


class TextStatsTests(unittest.TestCase):
    def test_counts_prose_not_markup(self):
        result = stats("# Heading\n\nOne two three. Four five!")
        self.assertEqual(result["words"], 6)
        self.assertEqual(result["sentences"], 2)


if __name__ == "__main__":
    unittest.main()
