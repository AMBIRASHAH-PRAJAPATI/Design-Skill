import unittest
from contrast import ratio

class T(unittest.TestCase):
    def test_black_white(self):
        self.assertAlmostEqual(ratio("#000", "#ffffff"), 21, 1)
    def test_oklch_matches(self):
        self.assertAlmostEqual(ratio("oklch(0 0 0)", "oklch(1 0 0)"), 21, 1)
    def test_bad_input(self):
        self.assertRaises(ValueError, ratio, "red", "#fff")

if __name__ == "__main__":
    unittest.main()
