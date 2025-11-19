import pytest
from openlib import is_prime


def test_is_prime_with_prime_number():
    # Branch: n is a prime (e.g., 13)
    assert is_prime(13) is True


def test_is_prime_with_composite_number():
    # Branch: n is composite (even composite and >2), e.g., 100
    assert is_prime(100) is False


def test_is_prime_with_non_int_raises():
    # Branch: invalid type should raise
    with pytest.raises(TypeError):
        is_prime(3.14)


@pytest.mark.parametrize("n,expected", [
    (2, True),    # edge case: 2 is prime
    (0, False),   # n < 2
    (1, False),
    (-3, False),  # negative number
])
def test_is_prime_edge_and_small_values(n, expected):
    assert is_prime(n) is expected


def test_is_prime_large_prime():
    # Test a known larger prime to exercise the loop up to sqrt(n)
    assert is_prime(104729) is True  # 104729 is the 10000th prime


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 7919, 104729])
def test_known_primes(p):
    """Parametrized: various known primes (small and larger) should be True."""
    assert is_prime(p) is True


@pytest.mark.parametrize("c", [4, 6, 8, 9, 10, 12, 15, 21, 25, 100, 1024, 104728])
def test_known_composites(c):
    """Parametrized: various known composite numbers should be False."""
    assert is_prime(c) is False
