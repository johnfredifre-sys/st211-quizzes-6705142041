from bank import BankAccount


def test_deposit_positive_amount_increases_balance():
    account = BankAccount(100)
    account.deposit(50)
    assert account.balance == 150
