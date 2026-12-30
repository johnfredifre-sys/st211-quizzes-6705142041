from unittest.mock import Mock
import pytest
from app import OrderProcessor


def test_order_charges_once():
    gateway = Mock()
    gateway.charge.return_value = "OK"
    assert OrderProcessor(gateway).process(250) == "Order processed: OK"
    gateway.charge.assert_called_once_with(250)

def test_invalid_amount_never_charges():
    gateway = Mock()
    with pytest.raises(ValueError):
        OrderProcessor(gateway).process(-10)
    gateway.charge.assert_not_called()
