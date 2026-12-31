from langgraph.types import interrupt

from sdc.agent.state import AgentState
from sdc.models import ApprovalDecision


def approve(state: AgentState) -> AgentState:
    """Human approval (increment 2.8). The graph PAUSES here until resumed with a decision.

    Resume payload: {"decision": "approve"|"edit"|"reject", "note": str, "draft_message": str?}
    """
    reply = interrupt(
        {"proposal": state["proposal"].model_dump(), "break_id": state["brk"].break_id}
    )
    decision = ApprovalDecision(reply["decision"])
    update: AgentState = {
        "decision": decision,
        "approver_note": reply.get("note", ""),
        "steps": state.get("steps", 0) + 1,
        "log": [*state.get("log", []), f"human decision: {decision}"],
    }
    if decision is ApprovalDecision.EDIT and reply.get("draft_message"):
        update["proposal"] = state["proposal"].model_copy(
            update={"draft_message": reply["draft_message"]}
        )
    return update
