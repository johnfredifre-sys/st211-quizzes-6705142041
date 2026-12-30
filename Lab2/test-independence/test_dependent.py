from bank import BankAccount

# Bad on purpose: test_b fails if run alone
shared = BankAccount(100)


def test_a_deposit():
    shared.deposit(50)
    assert shared.balance == 150


def test_b_withdraw():
    shared.withdraw(30)
    assert shared.balance == 120
