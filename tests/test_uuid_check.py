import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from uuid_check import inspect, is_uuid

class UuidTests(unittest.TestCase):
    def test_v4(self):
        info = inspect("550e8400-e29b-41d4-a716-446655440000")
        self.assertEqual(info["version"], 4)
        self.assertFalse(info["is_nil"])
    def test_braces_and_case_normalise(self):
        info = inspect("{550E8400-E29B-41D4-A716-446655440000}")
        self.assertEqual(info["canonical"], "550e8400-e29b-41d4-a716-446655440000")
    def test_nil(self):
        self.assertTrue(inspect("00000000-0000-0000-0000-000000000000")["is_nil"])
    def test_rejects_non_uuids(self):
        self.assertIsNone(inspect("not-a-uuid"))
        self.assertFalse(is_uuid("550e8400e29b41d4a716"))  # too short without dashes is fine for uuid.UUID? no: 28 hex chars is invalid
        self.assertIsNone(inspect(""))

if __name__ == "__main__":
    unittest.main()
