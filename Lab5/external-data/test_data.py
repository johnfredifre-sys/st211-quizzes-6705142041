import csv
import json
import pytest
from functions import is_valid_login


def load_json():
    with open("test_cases.json") as f:
        return [(c["input"], c["expected"]) for c in json.load(f)]

@pytest.mark.parametrize("text,expected", load_json())
def test_uppercase(text, expected):
    assert text.upper() == expected

def load_csv():
    with open("logins.csv") as f:
        return [(r["username"], r["password"], r["valid"] == "True")
                for r in csv.DictReader(f)]

@pytest.mark.parametrize("username,password,expected", load_csv())
def test_login(username, password, expected):
    assert is_valid_login(username, password) == expected
