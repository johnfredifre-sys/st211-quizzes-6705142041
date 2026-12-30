from shipping import calculate_shipping


def test_basic():
    assert calculate_shipping(10) == 20

def test_express():
    assert calculate_shipping(10, express=True) == 30
