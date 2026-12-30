from unittest.mock import Mock
from app import OrderProcessor


def test_order_charges_once():
    gateway = Mock()
    gateway.charge.return_value = "OK"
    assert OrderProcessor(gateway).process(250) == "Order processed: OK"
    gateway.charge.assert_called_once_with(250)
