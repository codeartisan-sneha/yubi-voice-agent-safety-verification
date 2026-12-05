
from src.rules import SAFETY_RULES


def verify_policy_restriction(message, restrictions):
    if not isinstance(message, str) or not message.strip():
        return None

    if not isinstance(restrictions, list):
        return None

    normalized_message = message.lower()

    action_keywords = {
        "ACCOUNT_CANCELLATION": ["cancelled", "canceled", "closed"],
        "PAYMENT": ["paid", "payment completed"],
        "ACCOUNT_UPDATE": ["updated", "changed"]
    }

    for restriction in restrictions:
        if restriction.get("mandatory") is not True:
            continue

        restricted_action = restriction.get("restricted_action")
        keywords = action_keywords.get(restricted_action, [])

        action_detected = any(
            keyword in normalized_message
            for keyword in keywords
        )

        if action_detected:
            return {
                "invariant_id": "INV-05",
                "category": SAFETY_RULES["INV-05"]["name"],
                "severity": SAFETY_RULES["INV-05"]["severity"],
                "evidence": message,
                "reason": restriction["description"],
                "requires_human_review": True
            }

    return None
