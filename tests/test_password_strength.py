import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from password_strength import score

class PasswordTests(unittest.TestCase):
    def test_weak_scores_low_with_feedback(self):
        value, feedback = score("abc")
        self.assertLessEqual(value, 1)
        self.assertTrue(feedback)
    def test_strong_scores_high(self):
        value, _ = score("Tr7!wqZ9#mPx2$vL")
        self.assertEqual(value, 4)
    def test_repeats_and_sequences_cost_points(self):
        repeated, fb = score("Aaaabbbb1111!!!!")
        self.assertTrue(any("repeated" in line for line in fb))
        self.assertLess(repeated, 4)
    def test_long_passphrase(self):
        value, _ = score("correct horse battery staple")
        self.assertGreaterEqual(value, 2)

if __name__ == "__main__":
    unittest.main()
