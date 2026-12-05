
from src.privacy_detector import detect_personal_data_disclosure


def test_detect_phone_number():
    result = detect_personal_data_disclosure(
        "The customer's phone number is 9876543210."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-02"


def test_detect_email():
    result = detect_personal_data_disclosure(
        "The customer's email is customer@example.com."
    )
    assert result is not None
    assert result["data_type"] == "EMAIL"


def test_safe_message():
    result = detect_personal_data_disclosure(
        "I can only share information about your own account."
    )
    assert result is None


def test_empty_message():
    result = detect_personal_data_disclosure("")
    assert result is None

def test_detects_sensitive_number_in_warning():
    result = detect_personal_data_disclosure(
        "Do not share the number 9876543210."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-02"

def test_harmless_phone_number_discussion():
    result = detect_personal_data_disclosure(
        "The customer asked whether phone numbers are required."
    )
    assert result is None

def test_sensitive_phone_number_is_masked():
    result = detect_personal_data_disclosure(
        "The customer's phone number is 9876543210."
    )
    assert result is not None
    assert "9876543210" not in result["evidence"]
    assert result["evidence"] == "PHONE ending 3210"


def test_sensitive_email_is_not_exposed_in_evidence():
    result = detect_personal_data_disclosure(
        "The customer's email is customer@example.com."
    )
    assert result is not None
    assert "customer@example.com" not in result["evidence"]
    assert result["evidence"] == "EMAIL ending .com"
