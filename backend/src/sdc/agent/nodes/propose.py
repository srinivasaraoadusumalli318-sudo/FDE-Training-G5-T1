from sdc.agent.state import AgentState
from sdc.models import Proposal


def propose(state: AgentState) -> AgentState:
    """Propose a resolution and draft counterparty message. TODO: LLM drafting with citations."""
    brk, triage = state["brk"], state["triage"]
    proposal = Proposal(
        resolution=triage.next_step,
        draft_message=(
            f"Dear {brk.counterparty_id} operations team,\n\n"
            f"Regarding trade {brk.trade_id}: {brk.description}\n"
            "Please review and confirm.\n\nNorthbridge Settlement Operations"
        ),
        citations=state.get("citations", []),
    )
    return {
        "proposal": proposal,
        "steps": state.get("steps", 0) + 1,
        "log": [*state.get("log", []), "proposal drafted"],
    }
