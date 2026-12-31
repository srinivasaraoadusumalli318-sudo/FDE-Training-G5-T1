import pytest

from sdc.guardrails.redaction import redact


@pytest.mark.parametrize(
    "text",
    ["pay to SSI-XXXX-1111 now", "account 123456789012", "IBAN GB29NWBK60161331926819"],
)
def test_account_numbers_are_redacted(text):
    assert "[REDACTED]" in redact(text)


def test_plain_text_untouched():
    assert redact("trade T-1001 is late") == "trade T-1001 is late"
