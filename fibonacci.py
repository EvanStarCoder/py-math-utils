"""Compute the nth Fibonacci number."""


def fibonacci(n: int) -> int:
    """Return the 0-indexed nth Fibonacci number.

    fibonacci(0) == 0, fibonacci(1) == 1, fibonacci(2) == 1, ...
    Raises ValueError for n < 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
