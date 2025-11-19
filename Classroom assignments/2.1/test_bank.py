import pytest

from bank import transfer


def test_transfer_normal():
    a = {"balance": 100}
    b = {"balance": 50}
    assert transfer(a, b, 30) is True
    assert a["balance"] == 70
    assert b["balance"] == 80


def test_transfer_negative():
    a, b = {"balance": 100}, {"balance": 50}
    with pytest.raises(ValueError):
        transfer(a, b, -10)


def test_transfer_zero_amount():
    a, b = {"balance": 100}, {"balance": 50}
    with pytest.raises(ValueError):
        transfer(a, b, 0)


def test_transfer_insufficient_balance():
    a, b = {"balance": 20}, {"balance": 50}
    with pytest.raises(ValueError):
        transfer(a, b, 50)


def test_transfer_exact_balance():
    a, b = {"balance": 50}, {"balance": 0}
    assert transfer(a, b, 50) is True
    assert a["balance"] == 0
    assert b["balance"] == 50


def test_transfer_non_numeric_amount():
    a, b = {"balance": 100}, {"balance": 0}
    with pytest.raises(TypeError):
        transfer(a, b, "10")


def test_transfer_missing_balance_key():
    a, b = {"bal": 100}, {"balance": 0}
    with pytest.raises(KeyError):
        transfer(a, b, 10)
