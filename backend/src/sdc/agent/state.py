"""Typed agent state (increment 2.6)."""

from __future__ import annotations

from typing import Any, TypedDict

from sdc.models import ApprovalDecision, Break, Citation, Proposal, TriageResult


class AgentState(TypedDict, total=False):
    brk: Break
    triage: TriageResult
    citations: list[Citation]
    trade: dict[str, Any] | None
    ssi: dict[str, Any] | None
    proposal: Proposal
    decision: ApprovalDecision
    approver_note: str
    escalated: bool
    outcome: str
    steps: int
    log: list[str]
