import unittest
from main import convert


class ConverterTests(unittest.TestCase):
    def test_metres(self):
        self.assertAlmostEqual(convert("1", 2.5), 250)

    def test_centimetres(self):
        self.assertAlmostEqual(convert("2", 75), 0.75)

    def test_kilograms(self):
        self.assertAlmostEqual(convert("3", 1.2), 1200)

    def test_grams(self):
        self.assertAlmostEqual(convert("4", 250), 0.25)

    def test_zero(self):
        self.assertEqual(convert("3", 0), 0)

    def test_invalid_value(self):
        for value in (-1, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                convert("1", value)

    def test_unknown_choice(self):
        with self.assertRaises(ValueError):
            convert("x", 5)


if __name__ == "__main__":
    unittest.main()
