import pytest


@pytest.fixture(scope="module")
def shared_config():
    return {"config": "loaded"}

def test_scope_a(shared_config):
    assert shared_config["config"] == "loaded"

def test_scope_b(shared_config):
    assert "config" in shared_config
