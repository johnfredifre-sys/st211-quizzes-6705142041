import pytest
from functions import apply_discount


@pytest.mark.parametrize("x", [1, 2, 3])
@pytest.mark.parametrize("y", [10, 20])
def test_cross_product(x, y):
    assert x + y > 0

@pytest.mark.parametrize("price,percent,expected", [
    pytest.param(100, 0, 100, id="no_discount"),
    pytest.param(100, 50, 50, id="half_off"),
    pytest.param(100, 100, 0, id="free"),
])
def test_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected

@pytest.mark.parametrize("bad", [-1, 101])
def test_invalid_percent(bad):
    with pytest.raises(ValueError):
        apply_discount(100, bad)
