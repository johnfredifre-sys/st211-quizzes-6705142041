"""Convert between Roman numerals and integers from 1 to 3999."""

PAIRS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def to_roman(number):
    if type(number) is not int:
        raise TypeError("Number must be an integer")
    if not 1 <= number <= 3999:
        raise ValueError("Number must be 1-3999")
    result = ""
    for value, symbol in PAIRS:
        count, number = divmod(number, value)
        result += symbol * count
    return result


# Every valid numeral, so badly formed ones such as IIII are rejected
NUMERALS = {to_roman(n): n for n in range(1, 4000)}


def to_integer(roman):
    if not isinstance(roman, str):
        raise TypeError("Roman numeral must be a string")
    try:
        return NUMERALS[roman.upper()]
    except KeyError:
        raise ValueError(f"Invalid Roman numeral: {roman!r}") from None
