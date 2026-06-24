# Architecture

## Goal

A collection of standalone Python math utility functions, each in its own module.

## Module map

Each function lives in its own file:
- `is_prime.py` → `is_prime(n: int) -> bool`
- `fibonacci.py` → `fibonacci(n: int) -> int`
- `factorial.py` → `factorial(n: int) -> int`
- `gcd.py` → `gcd(a: int, b: int) -> int`
- `sum_digits.py` → `sum_digits(n: int) -> int`

## Conventions

- Each module has a corresponding `test_<module>.py` using `unittest`.
- No external dependencies; standard library only.
- Python 3.10+.

## Forbidden changes unless explicitly requested

- Do not add external packages.
- Do not create a package structure (`__init__.py`) unless requested.
