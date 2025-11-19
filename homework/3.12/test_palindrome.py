import pytest

from palindrome import is_palindrome


def test_simple_palindrome():
    assert is_palindrome('madam') is True


def test_palindrome_with_punctuation_and_case():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_non_palindrome():
    assert is_palindrome('hello') is False


def test_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_invalid_type_raises():
    with pytest.raises(TypeError):
        is_palindrome(None)
