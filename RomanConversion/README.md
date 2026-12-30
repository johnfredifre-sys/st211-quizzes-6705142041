# Roman Numeral Converter

**Student:** Zaw Ye Yint Htoo (6705142041)

Converts in both directions for values 1 to 3999.

| Function | Example |
|---|---|
| `to_roman(2026)` | `"MMXXVI"` |
| `to_integer("xiv")` | `14` |

Invalid numerals and out-of-range numbers raise `ValueError`. Wrong types raise `TypeError`.

## How It Works
`to_roman` takes the largest value that fits, again and again. `to_integer` looks the text up in a table of all 3999 valid numerals, so forms such as `IIII` or `IC` are rejected.

## Run
```
cd RomanConversion
python -m pytest -v
```
