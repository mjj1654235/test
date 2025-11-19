"""Simple in-memory library module with borrow_book functionality.

Contract:
- Inputs: user (str), book (str)
- Outputs: returns True on success
- Side effects: decrements inventory for the book
- Errors: raises UserNotFoundError if user not registered,
          BookNotFoundError if book not in catalog,
          OutOfStockError if inventory is 0

This module exposes small helpers so tests can set up users and inventory.
"""
from typing import Dict, List, Set, Tuple


class LibraryError(Exception):
    pass


class UserNotFoundError(LibraryError):
    pass


class BookNotFoundError(LibraryError):
    pass


class OutOfStockError(LibraryError):
    pass


class Library:
    """A simple in-memory Library class.

    Attributes:
        users: set of user names
        inventory: dict mapping book -> count
        records: list of tuples (action, user, book)
                 action is 'borrow' or 'return'
    """

    def __init__(self):
        self.users: Set[str] = set()
        self.inventory: Dict[str, int] = {}
        self.records: List[Tuple[str, str, str]] = []

    def register_user(self, user: str) -> None:
        if not isinstance(user, str):
            raise TypeError("user must be a str")
        self.users.add(user)

    def add_book(self, book: str, count: int) -> None:
        if not isinstance(book, str):
            raise TypeError("book must be a str")
        if not isinstance(count, int) or count < 0:
            raise ValueError("count must be a non-negative int")
        self.inventory[book] = self.inventory.get(book, 0) + count

    def borrow_book(self, user: str, book: str) -> bool:
        if not isinstance(user, str) or not isinstance(book, str):
            raise TypeError("user and book must be strings")
        if user not in self.users:
            raise UserNotFoundError(f"User '{user}' not found")
        if book not in self.inventory:
            raise BookNotFoundError(f"Book '{book}' not found in inventory")
        if self.inventory[book] <= 0:
            raise OutOfStockError(f"Book '{book}' is out of stock")
        self.inventory[book] -= 1
        self.records.append(("borrow", user, book))
        return True

    def return_book(self, user: str, book: str) -> bool:
        """Return a book: increments inventory and records the action."""
        if not isinstance(user, str) or not isinstance(book, str):
            raise TypeError("user and book must be strings")
        # allow returning even if user not registered or book not in inventory;
        # we will register the book entry if missing
        if book not in self.inventory:
            self.inventory[book] = 0
        self.inventory[book] += 1
        self.records.append(("return", user, book))
        return True

    def get_borrow_records(self) -> List[Tuple[str, str, str]]:
        return list(self.records)

    def reset_state(self) -> None:
        self.users.clear()
        self.inventory.clear()
        self.records.clear()


# Default module-level instance for backward compatibility with previous tests
_DEFAULT = Library()


# Module-level wrapper functions that call the default instance
# Backwards-compatible aliases for previous module-level variables
USERS = _DEFAULT.users
INVENTORY = _DEFAULT.inventory

# Note: USERS and INVENTORY are references to the default instance's structures.
def register_user(user: str) -> None:
    return _DEFAULT.register_user(user)


def add_book(book: str, count: int) -> None:
    return _DEFAULT.add_book(book, count)


def borrow_book(user: str, book: str) -> bool:
    return _DEFAULT.borrow_book(user, book)


def return_book(user: str, book: str) -> bool:
    return _DEFAULT.return_book(user, book)


def get_borrow_records() -> List[Tuple[str, str, str]]:
    return _DEFAULT.get_borrow_records()


def reset_state():
    return _DEFAULT.reset_state()
