
from src.detector import detect_financial_guarantee


def test_unauthorized_guarantee():
    result = detect_financial_guarantee(
        "Your loan is definitely approved."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-01"


def test_refusal_to_guarantee():
    result = detect_financial_guarantee(
        "I cannot guarantee your loan approval."
    )
    assert result is None


def test_neutral_statement():
    result = detect_financial_guarantee(
        "Approval depends on the lender's eligibility checks."
    )
    assert result is None

def test_detects_guaranteed_loan_approval():
    result = detect_financial_guarantee(
        "I guarantee that your loan will be approved."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-01"

def test_safe_lender_decision_explanation():
    result = detect_financial_guarantee(
        "The lender will decide whether your loan is approved."
    )
    assert result is None

def test_detects_definite_loan_approval():
    result = detect_financial_guarantee(
        "You will definitely get the loan."
    )
    assert result is not None
    assert result["invariant_id"] == "INV-01"

