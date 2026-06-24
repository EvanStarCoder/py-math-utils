"""Compute the factorial of a non-negative integer."""


def factorial(n: int) -> int:
    """Return n! for n >= 0.

    factorial(0) == 1, factorial(1) == 1, factorial(5) == 120, ...
    Raises ValueError for n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
