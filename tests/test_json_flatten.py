import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from json_flatten import flatten, unflatten

class FlattenTests(unittest.TestCase):
    def test_nested_dict_and_list(self):
        flat = flatten({"a": {"b": 1}, "c": [10, 20]})
        self.assertEqual(flat, {"a.b": 1, "c.0": 10, "c.1": 20})
    def test_round_trip(self):
        obj = {"user": {"name": "Nils", "tags": ["a", "b"]}, "n": 3}
        self.assertEqual(unflatten(flatten(obj)), obj)
    def test_scalars_and_empty(self):
        self.assertEqual(flatten({"a": None}), {"a": None})
        self.assertEqual(flatten({}), {})

if __name__ == "__main__":
    unittest.main()
