import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from semver_compare import compare, parse, sort_versions

class SemverTests(unittest.TestCase):
    def test_numeric_not_lexical(self):
        self.assertEqual(compare("1.10.0", "1.9.9"), 1)
        self.assertEqual(compare("1.9.9", "1.10.0"), -1)
    def test_prerelease_before_release(self):
        self.assertEqual(compare("1.0.0-alpha", "1.0.0"), -1)
        self.assertEqual(compare("1.0.0-alpha", "1.0.0-alpha.1"), -1)
        self.assertEqual(compare("1.0.0-alpha.1", "1.0.0-alpha.beta"), -1)
        self.assertEqual(compare("1.0.0-beta.2", "1.0.0-beta.11"), -1)
    def test_v_prefix_and_build_metadata_ignored(self):
        self.assertEqual(compare("v1.2.3", "1.2.3"), 0)
        self.assertEqual(compare("1.2.3+build.5", "1.2.3"), 0)
    def test_sort(self):
        self.assertEqual(sort_versions(["2.0.0", "1.9.9", "1.10.0"]), ["1.9.9", "1.10.0", "2.0.0"])
    def test_invalid_raises(self):
        with self.assertRaises(ValueError):
            parse("1.2")

if __name__ == "__main__":
    unittest.main()
