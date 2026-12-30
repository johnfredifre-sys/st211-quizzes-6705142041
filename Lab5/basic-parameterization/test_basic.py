import pytest
from functions import is_even, factorial


@pytest.mark.parametrize("n,expected", [(2, True), (100, True), (1, False), (99, False)])
def test_is_even(n, expected):
    assert is_even(n) is expected

@pytest.mark.parametrize("n,expected", [(0, 1), (1, 1), (3, 6), (5, 120)])
def test_factorial(n, expected):
    assert factorial(n) == expected
