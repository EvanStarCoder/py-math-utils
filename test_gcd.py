import unittest

from gcd import gcd


class TestGcd(unittest.TestCase):
    def test_known_values(self):
        self.assertEqual(gcd(12, 8), 4)
        self.assertEqual(gcd(8, 12), 4)
        self.assertEqual(gcd(7, 7), 7)
        self.assertEqual(gcd(54, 24), 6)
        self.assertEqual(gcd(17, 13), 1)

    def test_zero(self):
        self.assertEqual(gcd(0, 5), 5)
        self.assertEqual(gcd(5, 0), 5)
        self.assertEqual(gcd(0, 0), 0)

    def test_negative_inputs(self):
        self.assertEqual(gcd(-12, 8), 4)
        self.assertEqual(gcd(12, -8), 4)
        self.assertEqual(gcd(-12, -8), 4)
        self.assertEqual(gcd(-7, -7), 7)


if __name__ == "__main__":
    unittest.main()
