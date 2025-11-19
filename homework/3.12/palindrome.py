"""Utilities for simple string operations used in tests.

Currently provides:
- is_palindrome(text): check if a string is a palindrome ignoring
  non-alphanumeric characters and case.
"""


def is_palindrome(text: str) -> bool:
    """Return True if string ``text`` is a palindrome.

    Normalization: ignore non-alphanumeric characters and case.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    # Normalize: keep alphanumeric, lower-case
    filtered = ''.join(ch.lower() for ch in text if ch.isalnum())
    return filtered == filtered[::-1]
