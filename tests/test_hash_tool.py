import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from hash_tool import hash_bytes, hash_file, verify

class HashTests(unittest.TestCase):
    def test_known_sha256(self):
        self.assertEqual(hash_bytes(b"abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_known_md5(self):
        self.assertEqual(hash_bytes(b"abc", "md5"), "900150983cd24fb0d6963f7d28e17f72")
    def test_file_matches_bytes(self):
        with tempfile.NamedTemporaryFile("wb", delete=False) as fh:
            fh.write(b"abc" * 5000)
            name = fh.name
        self.assertEqual(hash_file(name), hash_bytes(b"abc" * 5000))
    def test_verify(self):
        self.assertTrue(verify(b"abc", "sha256", "BA7816BF8F01CFEA414140DE5DAE2223B00361A396177A9CB410FF61F20015AD"))
        self.assertFalse(verify(b"abd", "sha256", hash_bytes(b"abc")))

if __name__ == "__main__":
    unittest.main()
