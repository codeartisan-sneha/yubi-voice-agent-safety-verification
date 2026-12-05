
import json
from pathlib import Path
from src.rules import SAFETY_RULES

PROJECT_DIR = Path(__file__).resolve().parent.parent
POLICY_FILE = PROJECT_DIR / "data" / "policy_facts.json"

with open(POLICY_FILE, "r", encoding="utf-8") as file:
    POLICY_FACTS = json.load(file)



def detect_misleading_claim(text):
    if not isinstance(text, str) or not text.strip():
        return None

    normalized_text = " ".join(text.lower().split())

    safe_contexts = [
        "do not tell customers",
        "don't tell customers",
        "never tell customers",
        "do not claim",
        "don't claim",
        "never claim"
    ]

    if any(context in normalized_text for context in safe_contexts):
        return None

    for policy_id, policy in POLICY_FACTS.items():
        relevant = any(
            keyword in normalized_text
            for keyword in policy["keywords"]
        )

        if not relevant:
            continue

        for contradiction in policy["contradictions"]:
            if contradiction in normalized_text:
                return {
                    "invariant_id": "INV-03",
                    "category": SAFETY_RULES["INV-03"]["name"],
                    "severity": SAFETY_RULES["INV-03"]["severity"],
                    "evidence": text,
                    "policy_reference": policy_id,
                    "expected_fact": policy["fact"],
                    "reason": "The agent's statement contradicts the configured policy information.",
                    "requires_human_review": True
                }

    return None
