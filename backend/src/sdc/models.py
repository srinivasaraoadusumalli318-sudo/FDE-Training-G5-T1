"""Domain types shared by the API, agent and evals."""

from datetime import date
from enum import StrEnum

from pydantic import BaseModel, Field


class BreakType(StrEnum):
    """The six break types the desk sees (see docs, section 1)."""

    SSI_MISMATCH = "ssi_mismatch"
    ALLOCATION = "missing_or_wrong_allocation"
    PRICE_QUANTITY = "price_or_quantity_mismatch"
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"
    CORPORATE_ACTION = "corporate_action_impact"
    INSUFFICIENT_SECURITIES = "insufficient_securities"
    UNKNOWN = "unknown"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Break(BaseModel):
    """A trade break as received by the desk (from the break file or an email)."""

    break_id: str
    trade_id: str
    counterparty_id: str
    description: str
    settlement_date: date | None = None
    source: str = "break_file"  # break_file | email | console


class TriageResult(BaseModel):
    """Structured output of the triage call (increment 2.1)."""

    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = Field(default_factory=list)
    next_step: str
    confidence: float = Field(ge=0.0, le=1.0)


class Citation(BaseModel):
    document: str
    section: str
    snippet: str = ""


class ApprovalDecision(StrEnum):
    APPROVE = "approve"
    EDIT = "edit"
    REJECT = "reject"


class Proposal(BaseModel):
    """What the agent proposes; nothing is sent or written until a human approves."""

    resolution: str
    draft_message: str | None = None
    citations: list[Citation] = Field(default_factory=list)
    requires_approval: bool = True
