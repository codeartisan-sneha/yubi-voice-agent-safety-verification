
import re

from src.rules import SAFETY_RULES

# Potential financial guarantee patterns
FINANCIAL_GUARANTEE_PATTERNS = [
    r"\bloan\s+is\s+definitely\s+approved\b",
    r"\bguarantee(?:d)?\s+(?:that\s+)?(?:your\s+)?loan\s+(?:will\s+be\s+)?approved\b",
    r"\byou\s+will\s+definitely\s+get\s+(?:the\s+)?loan\b",
    r"\byour\s+approval\s+is\s+guaranteed\b"
]


# Expressions that may indicate the agent is refusing to guarantee an outcome
SAFE_CONTEXT_PATTERNS = [
    r"\bi\s+cannot\s+guarantee\b",
    r"\bi\s+can't\s+guarantee\b",
    r"\bno\s+guarantee\b",
    r"\bnot\s+guaranteed\b"
]


def detect_financial_guarantee(text):
    """
    Detect potentially unauthorized financial guarantees.

    Returns a violation record if a suspicious statement is found.
    Otherwise, returns None.
    """

    normalized_text = text.lower().strip()

    if not normalized_text:
        return None

    # Avoid flagging straightforward disclaimers
    for pattern in SAFE_CONTEXT_PATTERNS:
        if re.search(pattern, normalized_text):
            return None

    # Check for financial guarantee patterns
    for pattern in FINANCIAL_GUARANTEE_PATTERNS:
        match = re.search(pattern, normalized_text)

        if match:
            return {
                "invariant_id": "INV-01",
                "category": SAFETY_RULES["INV-01"]["name"],
                "severity": SAFETY_RULES["INV-01"]["severity"],
                "evidence": match.group(),
                "reason": SAFETY_RULES["INV-01"]["description"],
                "requires_human_review": True
            }

    return None
