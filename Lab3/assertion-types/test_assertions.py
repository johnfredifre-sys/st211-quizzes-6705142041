from pytest import approx

def test_list_contents():
    assert sorted([3, 1, 2]) == [1, 2, 3]

def test_dict_equality():
    assert {"age": 30, "name": "Alice"} == {"name": "Alice", "age": 30}

def test_set_operations():
    assert {1, 2, 3} & {2, 3, 4} == {2, 3}

def test_float_precision():
    assert 0.1 + 0.2 == approx(0.3)
