def divide(a, b):
    """Return a / b. Let Python raise ZeroDivisionError for b == 0."""
    return a / b


def find_max(seq):
    """Return the maximum element from a non-empty sequence.

    Raises ValueError for empty sequences to match Pythonic behavior.
    """
    if len(seq) == 0:
        raise ValueError("empty sequence")
    return max(seq)


def get_item(seq, idx):
    """Return element at index `idx` (let IndexError propagate if out of range)."""
    return seq[idx]
