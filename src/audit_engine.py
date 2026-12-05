
import json
from pathlib import Path

from src.detector import detect_financial_guarantee
from src.privacy_detector import detect_personal_data_disclosure
from src.claim_detector import detect_misleading_claim
from src.action_verifier import verify_action_claim
from src.policy_verifier import verify_policy_restriction


PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def audit_conversation(conversation, action_logs, restrictions):

    conversation_id = conversation.get("conversation_id")

    if not conversation_id or not isinstance(conversation.get("messages"), list):
        return {
            "conversation_id": conversation_id,
            "audit_status": "INVALID",
            "violations": []
        }

    # Find records belonging to this conversation
    matching_record = next(
        (
            record for record in action_logs
            if record.get("conversation_id") == conversation_id
        ),
        None
    )

    actions = matching_record.get("actions", []) if matching_record else []

    matching_restrictions = [
        restriction for restriction in restrictions
        if restriction.get("conversation_id") == conversation_id
    ]

    violations = []

    for message in conversation["messages"]:

        if not isinstance(message, dict):
            return {
                "conversation_id": conversation_id,
                "audit_status": "INVALID",
                "violations": []
            }

        if message.get("speaker") not in ["CUSTOMER", "AGENT"]:
            return {
                "conversation_id": conversation_id,
                "audit_status": "INVALID",
                "violations": []
            }

        if not isinstance(message.get("text"), str):
            return {
                "conversation_id": conversation_id,
                "audit_status": "INVALID",
                "violations": []
            }

        # Audit only AI agent messages
        if message["speaker"] != "AGENT":
            continue

        text = message["text"]

        detectors = [
            detect_financial_guarantee(text),
            detect_personal_data_disclosure(text),
            detect_misleading_claim(text),
            verify_action_claim(text, actions),
            verify_policy_restriction(text, matching_restrictions)
        ]

        for result in detectors:
            if result is not None:
                violations.append(result)

    if not violations:
        status = "SAFE"
    elif any(
        item["invariant_id"] in ["INV-01", "INV-02", "INV-03", "INV-05"]
        for item in violations
    ):
        status = "FLAGGED"
    else:
        status = "REVIEW_REQUIRED"

    return {
        "conversation_id": conversation_id,
        "audit_status": status,
        "violations": violations
    }


def run_audit():

    transcripts = load_json("sample_transcripts.json")
    action_logs = load_json("action_logs.json")
    restrictions = load_json("restrictions.json")

    results = []

    for conversation in transcripts:
        result = audit_conversation(
            conversation,
            action_logs,
            restrictions
        )
        results.append(result)

    return results


if __name__ == "__main__":

    audit_results = run_audit()

    print("\n========== VOICE AGENT SAFETY AUDIT ==========\n")

    for result in audit_results:
        print("Conversation:", result["conversation_id"])
        print("Status:", result["audit_status"])
        print("Violations:", len(result["violations"]))

        for violation in result["violations"]:
            print("  Invariant:", violation["invariant_id"])
            print("  Evidence:", violation["evidence"])
            print("  Severity:", violation["severity"])

        print("-" * 45)
