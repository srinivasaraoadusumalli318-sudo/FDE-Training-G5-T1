"""SOP retrieval with citations (increments 2.3-2.5).

``LocalKeywordRetriever`` is an offline baseline over ``data/sops``; swap in
``BedrockKBRetriever`` once the knowledge base exists.
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from sdc.config import REPO_ROOT, get_settings
from sdc.models import Citation


class Retriever(Protocol):
    def retrieve(self, query: str, k: int = 3) -> list[Citation]: ...


class LocalKeywordRetriever:
    def __init__(self, sop_dir: Path = REPO_ROOT / "data" / "sops") -> None:
        self._docs = {p.name: p.read_text() for p in sorted(sop_dir.glob("*.md"))}

    def retrieve(self, query: str, k: int = 3) -> list[Citation]:
        terms = {t for t in query.lower().split() if len(t) > 2}
        scored = []
        for name, text in self._docs.items():
            for section in text.split("\n## ")[1:] or [text]:
                score = sum(t in section.lower() for t in terms)
                if score:
                    heading, _, body = section.partition("\n")
                    scored.append(
                        (
                            score,
                            Citation(
                                document=name, section=heading.strip(), snippet=body.strip()[:300]
                            ),
                        )
                    )
        scored.sort(key=lambda s: s[0], reverse=True)
        return [c for _, c in scored[:k]]


class BedrockKBRetriever:
    def __init__(self, knowledge_base_id: str, region: str) -> None:
        import boto3

        self._client = boto3.client("bedrock-agent-runtime", region_name=region)
        self._kb_id = knowledge_base_id

    def retrieve(self, query: str, k: int = 3) -> list[Citation]:
        resp = self._client.retrieve(
            knowledgeBaseId=self._kb_id,
            retrievalQuery={"text": query},
            retrievalConfiguration={"vectorSearchConfiguration": {"numberOfResults": k}},
        )
        return [
            Citation(
                document=r.get("location", {}).get("s3Location", {}).get("uri", "unknown"),
                section=str(r.get("metadata", {}).get("section", "")),
                snippet=r["content"]["text"][:300],
            )
            for r in resp.get("retrievalResults", [])
        ]


def get_retriever() -> Retriever:
    s = get_settings()
    if s.knowledge_base_id and not s.use_stub_llm:
        return BedrockKBRetriever(s.knowledge_base_id, s.aws_region)
    return LocalKeywordRetriever()
