import pytest
from validators import validate_email, validate_age

def test_valid_email_accepted():
    assert validate_email("student@siam.ac.th") is True

def test_email_without_at_rejected():
    with pytest.raises(ValueError):
        validate_email("notanemail.com")

def test_email_without_domain_rejected():
    with pytest.raises(ValueError):
        validate_email("user@")

def test_boundary_ages_accepted():
    assert validate_age(0) is True
    assert validate_age(150) is True

def test_negative_age_rejected():
    with pytest.raises(ValueError):
        validate_age(-5)

def test_age_as_string_rejected():
    with pytest.raises(TypeError):
        validate_age("twenty")
