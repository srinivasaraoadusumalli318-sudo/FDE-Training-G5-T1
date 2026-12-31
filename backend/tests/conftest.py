import json

import pytest
from fastapi.testclient import TestClient

from sdc.api.main import create_app
from sdc.llm import LLMResponse
from sdc.models import Break


class FakeLLM:
    """Returns queued replies in order; records prompts for assertions."""

    def __init__(self, *replies: str) -> None:
        self.replies = list(replies)
        self.prompts: list[str] = []

    def converse(self, prompt: str, system: str | None = None) -> LLMResponse:
        self.prompts.append(prompt)
        return LLMResponse(text=self.replies.pop(0) if self.replies else "")


def triage_json(break_type="ssi_mismatch", confidence=0.9) -> str:
    return json.dumps(
        {
            "break_type": break_type,
            "severity": "medium",
            "missing_fields": [],
            "next_step": "Compare SSI",
            "confidence": confidence,
        }
    )


@pytest.fixture
def ssi_break() -> Break:
    return Break(
        break_id="B-0001",
        trade_id="T-1001",
        counterparty_id="CP-001",
        description="Counterparty SSI custodian BIC does not match.",
    )


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app())  # stub LLM by default
