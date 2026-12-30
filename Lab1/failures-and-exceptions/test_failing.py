from calculator import add


def test_add_fixed():
    assert add(2, 2) == 4  # was 5 on purpose, to read the failure
