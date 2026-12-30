import pytest


@pytest.fixture(params=["chrome", "firefox", "safari"])
def browser(request):
    yield request.param

def test_browser(browser):
    assert browser
