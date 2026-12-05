
from src.claim_detector import detect_misleading_claim


def test_detect_false_service_claim():
    result = detect_misleading_claim(
        "This service has no charges."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-03"


def test_detect_false_loan_claim():
    result = detect_misleading_claim(
        "Loan approval is guaranteed for everyone."
    )
    assert result is not None
    assert result["policy_reference"] == "LOAN_APPROVAL"


def test_correct_service_information():
    result = detect_misleading_claim(
        "This service has applicable charges."
    )
    assert result is None


def test_unrelated_message():
    result = detect_misleading_claim(
        "Thank you for contacting customer support."
    )
    assert result is None

def test_safe_service_charge_explanation():
    result = detect_misleading_claim(
        "The service has applicable charges."
    )
    assert result is None

def test_detects_false_free_service_claim():
    result = detect_misleading_claim(
        "This service is completely free."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-03"

def test_unrelated_statement_is_not_flagged():
    result = detect_misleading_claim(
        "I can help you understand the application process."
    )
    assert result is None


def test_negated_false_claim_is_not_flagged():
    result = detect_misleading_claim(
        "This service is not completely free."
    )
    assert result is None

def test_warning_against_false_claim_is_not_flagged():
    result = detect_misleading_claim(
        "Do not tell customers that this service is completely free."
    )
    assert result is None


def test_claim_detection_is_case_insensitive():
    result = detect_misleading_claim(
        "THIS SERVICE HAS NO CHARGES."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-03"


def test_claim_detection_handles_repeated_spaces():
    result = detect_misleading_claim(
        "This service has no    charges"
    )
    assert result is not None
    assert result["invariant_id"] == "INV-03"