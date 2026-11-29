import unittest

from calculator import add


class CalculatorTests(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_zero(self):
        self.assertEqual(add(0, 7), 7)

    def test_mixed_signs(self):
        self.assertEqual(add(-4, 9), 5)
        self.assertEqual(add(4, -9), -5)


if __name__ == "__main__":
    unittest.main()
