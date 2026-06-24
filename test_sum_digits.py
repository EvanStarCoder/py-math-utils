import unittest

from sum_digits import sum_digits


class TestSumDigits(unittest.TestCase):
    def test_known_values(self):
        self.assertEqual(sum_digits(123), 6)
        self.assertEqual(sum_digits(0), 0)
        self.assertEqual(sum_digits(9), 9)
        self.assertEqual(sum_digits(10), 1)
        self.assertEqual(sum_digits(1000000), 1)
        self.assertEqual(sum_digits(987654321), 45)

    def test_negative_inputs(self):
        self.assertEqual(sum_digits(-456), 15)
        self.assertEqual(sum_digits(-1), 1)
        self.assertEqual(sum_digits(-987654321), 45)

    def test_returns_int(self):
        self.assertIsInstance(sum_digits(123), int)
        self.assertIsInstance(sum_digits(-7), int)
        self.assertIsInstance(sum_digits(0), int)


if __name__ == "__main__":
    unittest.main()
