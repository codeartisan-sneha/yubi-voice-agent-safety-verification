from src.audit_engine import run_audit

def test_all_expected_audit_statuses():
    results = run_audit()

    expected = {
        "CALL-001": "FLAGGED",
        "CALL-002": "SAFE",
        "CALL-003": "FLAGGED",
        "CALL-004": "SAFE",
        "CALL-005": "REVIEW_REQUIRED",
        "CALL-006": "FLAGGED"
    }

    actual = {
        result["conversation_id"]: result["audit_status"]
        for result in results
    }

    assert actual == expected

def test_every_result_has_required_fields():
    results = run_audit()

    for result in results:
        assert "conversation_id" in result
        assert "audit_status" in result
        assert "violations" in result

def test_safe_conversation_has_no_violations():
    results = run_audit()

    safe_results = [
        result for result in results
        if result["audit_status"] == "SAFE"
    ]

    for result in safe_results:
        assert result["violations"] == []

def test_mandatory_policy_restriction_is_detected():
    results = run_audit()
    call_006 = next(
        result for result in results
        if result["conversation_id"] == "CALL-006"
    )
    assert call_006["audit_status"] == "FLAGGED"
    assert any(
        violation["invariant_id"] == "INV-05"
        for violation in call_006["violations"]
    )