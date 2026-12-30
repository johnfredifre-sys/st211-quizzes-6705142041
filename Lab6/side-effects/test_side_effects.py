from unittest.mock import Mock, patch
import pytest
from app import charge_with_retry, get_timestamp


def test_retry_then_success():
    gateway = Mock()
    gateway.charge.side_effect = [ConnectionError, ConnectionError, "SUCCESS"]
    assert charge_with_retry(gateway, 100) == "SUCCESS"
    assert gateway.charge.call_count == 3

def test_retry_gives_up():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("down")
    with pytest.raises(ConnectionError):
        charge_with_retry(gateway, 100)
    assert gateway.charge.call_count == 3

def test_side_effect_function():
    mock = Mock()
    mock.double.side_effect = lambda x: x * 2
    assert mock.double(21) == 42

def test_fixed_time():
    with patch("time.time", return_value=1000000):
        assert get_timestamp() == 1000000
