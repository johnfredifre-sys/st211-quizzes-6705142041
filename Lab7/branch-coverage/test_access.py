import pytest
from access import check_access


@pytest.mark.parametrize("role,active,result", [
    ("admin", True, "granted"), ("admin", False, "denied"),
    ("user", True, "denied"), ("user", False, "denied"),
])
def test_access(role, active, result):
    assert check_access(role, active) == result
