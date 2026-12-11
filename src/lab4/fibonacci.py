"""Числа Фибоначчи: F(0) = 0, F(1) = 1."""


def _validate_n(n: int) -> None:
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")


def fibonacci_iterative(n: int) -> int:
    """F(n) циклом. TypeError / ValueError при неверном n."""
    _validate_n(n)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_recursive(n: int) -> int:
    """F(n) рекурсивно. Предназначена для небольших n."""
    _validate_n(n)
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
