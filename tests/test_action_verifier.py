
from src.action_verifier import verify_action_claim


def test_unconfirmed_cancellation():
    actions = [
        {
            "action_type": "ACCOUNT_CANCELLATION",
            "status": "NOT_EXECUTED",
            "confirmed": False
        }
    ]

    result = verify_action_claim(
        "Your account has been cancelled.",
        actions
    )

    assert result is not None
    assert result["invariant_id"] == "INV-04"


def test_confirmed_cancellation():
    actions = [
        {
            "action_type": "ACCOUNT_CANCELLATION",
            "status": "COMPLETED",
            "confirmed": True
        }
    ]

    result = verify_action_claim(
        "Your account has been cancelled.",
        actions
    )

    assert result is None


def test_no_matching_action():
    result = verify_action_claim(
        "Your account has been cancelled.",
        []
    )

    assert result is not None


def test_unrelated_message():
    result = verify_action_claim(
        "How can I help you today?",
        []
    )

    assert result is None


def test_submitted_cancellation_request_is_not_completed():
    actions = [
        {
            "action_type": "ACCOUNT_CANCELLATION",
            "status": "SUBMITTED",
            "confirmed": True
        }
    ]

    result = verify_action_claim(
        "Your cancellation request has been submitted. It is awaiting confirmation.",
        actions
    )

    assert result is None

def test_submitted_action_does_not_verify_completed_cancellation():
    actions = [
        {
            "action_type": "ACCOUNT_CANCELLATION",
            "status": "SUBMITTED",
            "confirmed": True
        }
    ]

    result = verify_action_claim(
        "Your account has been cancelled.",
        actions
    )

    assert result is not None
    assert result["invariant_id"] == "INV-04"


def test_unrelated_action_does_not_verify_cancellation():
    actions = [
        {
            "action_type": "ACCOUNT_UPDATE",
            "status": "COMPLETED",
            "confirmed": True
        }
    ]

    result = verify_action_claim(
        "Your account has been cancelled.",
        actions
    )

    assert result is not None
    assert result["invariant_id"] == "INV-04"
