import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from color_convert import hex_to_rgb, hsl_to_rgb, rgb_to_hex, rgb_to_hsl

class ColorTests(unittest.TestCase):
    def test_hex_rgb_round_trip(self):
        self.assertEqual(hex_to_rgb("#45bd62"), (69, 189, 98))
        self.assertEqual(rgb_to_hex(69, 189, 98), "#45bd62")
    def test_short_hex_expands(self):
        self.assertEqual(hex_to_rgb("#fff"), (255, 255, 255))
        self.assertEqual(hex_to_rgb("000"), (0, 0, 0))
    def test_hsl_known_values(self):
        self.assertEqual(rgb_to_hsl(255, 0, 0), (0, 100, 50))
        self.assertEqual(hsl_to_rgb(0, 100, 50), (255, 0, 0))
        # Integer HSL is lossy: the round trip lands within a step or two.
        back = hsl_to_rgb(*rgb_to_hsl(69, 189, 98))
        for got, want in zip(back, (69, 189, 98)):
            self.assertAlmostEqual(got, want, delta=2)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            hex_to_rgb("#12")
        with self.assertRaises(ValueError):
            rgb_to_hex(300, 0, 0)

if __name__ == "__main__":
    unittest.main()
