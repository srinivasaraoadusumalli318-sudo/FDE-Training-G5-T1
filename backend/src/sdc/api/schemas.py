from typing import Literal

from pydantic import BaseModel

from sdc.models import ApprovalDecision, Proposal, TriageResult


class RunStatus(BaseModel):
    thread_id: str
    status: Literal["awaiting_approval", "done"]
    triage: TriageResult | None = None
    proposal: Proposal | None = None
    outcome: str | None = None
    log: list[str] = []


class DecisionRequest(BaseModel):
    decision: ApprovalDecision
    note: str = ""
    draft_message: str | None = None
