def transfer(accountA, accountB, amount):
    # Basic type checks
    if not (isinstance(accountA, dict) and isinstance(accountB, dict)):
        raise TypeError("accounts must be dict-like")
    if 'balance' not in accountA or 'balance' not in accountB:
        raise KeyError("accounts must have 'balance' key")

    # Ensure amount is a number
    if not isinstance(amount, (int, float)):
        raise TypeError("amount must be a number")

    if amount <= 0:
        raise ValueError("转账金额必须为正数")
    if accountA['balance'] < amount:
        raise ValueError("余额不足")
    accountA['balance'] -= amount
    accountB['balance'] += amount
    return True
