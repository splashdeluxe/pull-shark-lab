import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from case_convert import split_words, to_camel, to_kebab, to_pascal, to_snake

class CaseTests(unittest.TestCase):
    def test_from_camel(self):
        self.assertEqual(to_snake("jobSearchResults"), "job_search_results")
        self.assertEqual(to_kebab("jobSearchResults"), "job-search-results")
        self.assertEqual(to_pascal("jobSearchResults"), "JobSearchResults")
    def test_from_snake(self):
        self.assertEqual(to_camel("job_search_results"), "jobSearchResults")
        self.assertEqual(to_pascal("job_search_results"), "JobSearchResults")
    def test_acronym_boundary(self):
        self.assertEqual(split_words("parseHTTPResponse"), ["parse", "http", "response"])
        self.assertEqual(to_snake("parseHTTPResponse"), "parse_http_response")
    def test_empty(self):
        self.assertEqual(to_camel(""), "")
        self.assertEqual(to_snake(""), "")

if __name__ == "__main__":
    unittest.main()
