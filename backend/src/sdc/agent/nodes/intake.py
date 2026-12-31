from sdc.agent.state import AgentState


def intake(state: AgentState) -> AgentState:
    """Receive a break record or email. TODO: parse emails/PDFs (Textract/Bedrock)."""
    return {"steps": state.get("steps", 0) + 1, "log": [f"intake {state['brk'].break_id}"]}
