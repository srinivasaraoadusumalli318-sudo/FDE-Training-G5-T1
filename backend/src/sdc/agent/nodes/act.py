from sdc.agent.state import AgentState
from sdc.models import ApprovalDecision


def act(state: AgentState) -> AgentState:
    """Only reached after explicit approval. TODO: send via ops console / write batch file (3.4)."""
    assert state.get("decision") in (ApprovalDecision.APPROVE, ApprovalDecision.EDIT)  # noqa: S101
    return {"outcome": "actioned", "log": [*state.get("log", []), "action queued"]}


def escalate(state: AgentState) -> AgentState:
    return {
        "escalated": True,
        "outcome": "escalated",
        "log": [*state.get("log", []), "escalated: low confidence or step budget"],
    }


def log_decision(state: AgentState) -> AgentState:
    """Final audit entry. TODO (4.3): emit to Langfuse / audit store."""
    outcome = state.get("outcome") or (
        "rejected" if state.get("decision") is ApprovalDecision.REJECT else "unknown"
    )
    return {"outcome": outcome, "log": [*state.get("log", []), f"done: {outcome}"]}
