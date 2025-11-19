def isValidPassword(s):
    """Return True if password `s` meets simple rules:
    - length between 6 and 12 inclusive
    - contains at least one letter and at least one digit
    """
    if not isinstance(s, str):
        return False
    n = len(s)
    if n < 6 or n > 12:
        return False
    has_digit = any(ch.isdigit() for ch in s)
    has_alpha = any(ch.isalpha() for ch in s)
    return has_digit and has_alpha
