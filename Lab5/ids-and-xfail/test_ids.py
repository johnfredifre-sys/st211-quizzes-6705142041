import pytest
from functions import apply_discount


@pytest.mark.parametrize("price,percent,expected", [
    pytest.param(100, 0, 100, id="no_discount"),
    pytest.param(100, 50, 50, id="half_off"),
    pytest.param(100, 100, 0, id="free"),
])
def test_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected

@pytest.mark.parametrize("value,expected", [
    (2, 4),
    pytest.param(5, 20, marks=pytest.mark.xfail(reason="5**2 is 25")),
])
def test_square(value, expected):
    assert value ** 2 == expected
