"""Compute the sum of the digits of an integer."""


def sum_digits(n: int) -> int:
    """Return the sum of the digits of the absolute value of n.

    sum_digits(123) == 6, sum_digits(-456) == 15, sum_digits(0) == 0.
    """
    return sum(int(d) for d in str(abs(n)))
