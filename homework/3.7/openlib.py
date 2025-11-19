"""A tiny example open-source-style utility module.

Provides is_prime(n) with clear, testable branches:
- type checking (raise TypeError for non-int)
- n < 2 -> False
- even numbers -> False (except 2)
- trial division up to sqrt(n) to detect primes
"""
import math


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, False otherwise.

    Raises TypeError if n is not an int.
    """
    if not isinstance(n, int):
        raise TypeError("n must be an int")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = int(math.isqrt(n))
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True
