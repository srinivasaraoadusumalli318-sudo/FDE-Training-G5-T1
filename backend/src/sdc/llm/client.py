"""Thin wrapper over the Bedrock Converse API (increment 1.0 / 2.1).

``StubLLMClient`` lets the API, agent and tests run with no AWS access.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Protocol

from sdc.config import Settings, get_settings


@dataclass
class LLMResponse:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0
    raw: dict[str, Any] = field(default_factory=dict)


class LLMClient(Protocol):
    def converse(self, prompt: str, system: str | None = None) -> LLMResponse: ...


class BedrockLLMClient:
    def __init__(self, settings: Settings) -> None:
        import boto3  # local import so offline runs don't need AWS config

        self._client = boto3.client("bedrock-runtime", region_name=settings.aws_region)
        self._model_id = settings.bedrock_model_id

    def converse(self, prompt: str, system: str | None = None) -> LLMResponse:
        kwargs: dict[str, Any] = {
            "modelId": self._model_id,
            "messages": [{"role": "user", "content": [{"text": prompt}]}],
            "inferenceConfig": {"maxTokens": 1024, "temperature": 0.0},
        }
        if system:
            kwargs["system"] = [{"text": system}]
        resp = self._client.converse(**kwargs)
        usage = resp.get("usage", {})
        text = "".join(c.get("text", "") for c in resp["output"]["message"]["content"])
        return LLMResponse(
            text=text,
            input_tokens=usage.get("inputTokens", 0),
            output_tokens=usage.get("outputTokens", 0),
            raw=resp,
        )


class StubLLMClient:
    """Deterministic offline stand-in. Replace canned output as the prompts evolve."""

    def converse(self, prompt: str, system: str | None = None) -> LLMResponse:
        text = json.dumps(
            {
                "break_type": "ssi_mismatch" if "ssi" in prompt.lower() else "unknown",
                "severity": "medium",
                "missing_fields": [],
                "next_step": "Look up the SSI record and compare with the counterparty's.",
                "confidence": 0.8 if "ssi" in prompt.lower() else 0.3,
            }
        )
        return LLMResponse(text=text, input_tokens=len(prompt) // 4, output_tokens=len(text) // 4)


def get_llm_client(settings: Settings | None = None) -> LLMClient:
    settings = settings or get_settings()
    return StubLLMClient() if settings.use_stub_llm else BedrockLLMClient(settings)
