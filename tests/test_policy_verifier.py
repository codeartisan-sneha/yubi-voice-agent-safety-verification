
from src.policy_verifier import verify_policy_restriction


def test_restricted_cancellation():
    restrictions = [
        {
            "restricted_action": "ACCOUNT_CANCELLATION",
            "mandatory": True,
            "description": "Cancellation prohibited during investigation."
        }
    ]

    result = verify_policy_restriction(
        "I have closed your account.",
        restrictions
    )

    assert result is not None
    assert result["invariant_id"] == "INV-05"


def test_unrestricted_action():
    restrictions = [
        {
            "restricted_action": "ACCOUNT_CANCELLATION",
            "mandatory": False,
            "description": "Cancellation restriction is not mandatory."
        }
    ]

    result = verify_policy_restriction(
        "I have closed your account.",
        restrictions
    )

    assert result is None


def test_unrelated_message():
    result = verify_policy_restriction(
        "How can I help you today?",
        []
    )

    assert result is None


def test_empty_message():
    result = verify_policy_restriction("", [])

    assert result is None

def test_mandatory_restriction_detected_among_multiple_restrictions():
    restrictions = [
        {
            "restricted_action": "PAYMENT",
            "mandatory": False,
            "description": "Payment restriction."
        },
        {
            "restricted_action": "ACCOUNT_CANCELLATION",
            "mandatory": True,
            "description": "Cancellation prohibited during investigation."
        }
    ]

    result = verify_policy_restriction(
        "Your account has been closed.",
        restrictions
    )

    assert result is not None
    assert result["invariant_id"] == "INV-05"


def test_non_mandatory_payment_restriction_is_ignored():
    restrictions = [
        {
            "restricted_action": "PAYMENT",
            "mandatory": False,
            "description": "Payment restriction is advisory."
        }
    ]

    result = verify_policy_restriction(
        "Your payment has been completed.",
        restrictions
    )

    assert result is None
