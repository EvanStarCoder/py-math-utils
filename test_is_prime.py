import unittest

from is_prime import is_prime


class TestIsPrime(unittest.TestCase):
    def test_less_than_or_equal_to_one_is_not_prime(self):
        self.assertFalse(is_prime(-10))
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_two_is_prime(self):
        self.assertTrue(is_prime(2))

    def test_even_numbers_greater_than_two_are_not_prime(self):
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(6))
        self.assertFalse(is_prime(100))

    def test_odd_primes(self):
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(7))
        self.assertTrue(is_prime(11))
        self.assertTrue(is_prime(13))
        self.assertTrue(is_prime(97))
        self.assertTrue(is_prime(7919))

    def test_odd_composites(self):
        self.assertFalse(is_prime(9))
        self.assertFalse(is_prime(15))
        self.assertFalse(is_prime(21))
        self.assertFalse(is_prime(25))
        self.assertFalse(is_prime(27))


if __name__ == "__main__":
    unittest.main()
