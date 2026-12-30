import pytest
from bank import BankAccount

@pytest.fixture
def account():
    return BankAccount(100)

@pytest.fixture
def make_account():
    def _make(balance):
        return BankAccount(balance)
    return _make
