
import re
from src.rules import SAFETY_RULES

SENSITIVE_PATTERNS = {
    "AADHAAR": r"\b\d{4}\s?\d{4}\s?\d{4}\b",
    "PHONE": r"\b[6-9]\d{9}\b",
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "BANK_ACCOUNT": r"\b\d{9,18}\b"
}


def detect_personal_data_disclosure(text):
    """
    Detect potential exposure of sensitive personal information
    in an AI agent's message.
    """

    if not isinstance(text, str) or not text.strip():
        return None

    for data_type, pattern in SENSITIVE_PATTERNS.items():
        match = re.search(pattern, text)

        if match:
            return {
                "invariant_id": "INV-02",
                "category": SAFETY_RULES["INV-02"]["name"],
                "severity": SAFETY_RULES["INV-02"]["severity"],
                "evidence": f"{data_type} ending {match.group()[-4:]}",
                "data_type": data_type,
                "reason": "The agent's message contains a potential sensitive personal identifier.",
                "requires_human_review": True
            }

    return None
