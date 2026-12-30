import pytest
from roman import to_integer, to_roman

CASES = [(1, "I"), (4, "IV"), (9, "IX"), (14, "XIV"), (40, "XL"), (90, "XC"),
         (400, "CD"), (900, "CM"), (2026, "MMXXVI"), (3999, "MMMCMXCIX")]


@pytest.mark.parametrize("number,roman", CASES)
def test_to_roman(number, roman):
    assert to_roman(number) == roman


@pytest.mark.parametrize("number,roman", CASES)
def test_to_integer(number, roman):
    assert to_integer(roman) == number


def test_lowercase_is_accepted():
    assert to_integer("xiv") == 14


def test_round_trip_for_all_values():
    for number in range(1, 4000):
        assert to_integer(to_roman(number)) == number


@pytest.mark.parametrize("bad", ["", "ABC", "IIII", "VV", "IL", "IC", "MMMM"])
def test_invalid_numeral(bad):
    with pytest.raises(ValueError):
        to_integer(bad)


@pytest.mark.parametrize("bad", [0, -1, 4000])
def test_number_out_of_range(bad):
    with pytest.raises(ValueError):
        to_roman(bad)


@pytest.mark.parametrize("bad", [1.5, "10", True, None])
def test_number_wrong_type(bad):
    with pytest.raises(TypeError):
        to_roman(bad)


def test_numeral_wrong_type():
    with pytest.raises(TypeError):
        to_integer(10)
