"""Local PII redaction (increment 3.7). Account numbers must never reach logs or traces.

Complements (does not replace) Bedrock Guardrails.
"""

import re

# Synthetic account formats in the data pack: ACC-XXXX-0001 / SSI-XXXX-1111, plus long digit runs.
_PATTERNS = [
    re.compile(r"\b(?:ACC|SSI)-[A-Z0-9]{4}-\d{4}\b"),
    re.compile(r"\b\d{8,18}\b"),
    re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),  # IBAN-like
]


def redact(text: str, replacement: str = "[REDACTED]") -> str:
    for pattern in _PATTERNS:
        text = pattern.sub(replacement, text)
    return text
