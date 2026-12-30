from unittest.mock import patch
import pytest
from app import describe_weather


@pytest.mark.parametrize("temp,word", [(-5, "Freezing"), (0, "Cold"), (15, "Pleasant"), (25, "Hot")])
def test_weather(temp, word):
    with patch("app.get_temperature", return_value=temp):
        assert describe_weather() == word
