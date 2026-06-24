"""Compute the greatest common divisor of two integers."""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b.

    gcd(12, 8) == 4, gcd(0, 5) == 5, gcd(7, 7) == 7, gcd(-12, 8) == 4.
    """
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
