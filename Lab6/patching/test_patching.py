from unittest.mock import patch
from app import notify_user, PaymentGateway, OrderProcessor


@patch("app.send_email")
def test_notify_does_not_send_real_email(mock_send):
    assert notify_user("a@b.com") == "Notified a@b.com"
    mock_send.assert_called_once_with("a@b.com", "Welcome!")

def test_patch_object():
    with patch.object(PaymentGateway, "charge", return_value="MOCKED"):
        assert "MOCKED" in OrderProcessor(PaymentGateway()).process(50)
