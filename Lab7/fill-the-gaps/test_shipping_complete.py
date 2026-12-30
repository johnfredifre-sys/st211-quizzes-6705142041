import pytest
from shipping import calculate_shipping, free_shipping_eligible


def test_basic():
    assert calculate_shipping(10) == 20

def test_express():
    assert calculate_shipping(10, express=True) == 30

def test_bad_weight():
    with pytest.raises(ValueError):
        calculate_shipping(-5)

def test_heavy():
    assert calculate_shipping(150) == 350

@pytest.mark.parametrize("total,ok", [(999, False), (1000, True)])
def test_free_shipping(total, ok):
    assert free_shipping_eligible(total) is ok
