from sdc import tools
from sdc.agent.state import AgentState
from sdc.rag.retriever import Retriever


def retrieve_sop(state: AgentState, *, retriever: Retriever) -> AgentState:
    query = f"{state['triage'].break_type.value.replace('_', ' ')} {state['brk'].description}"
    citations = retriever.retrieve(query)
    return {
        "citations": citations,
        "steps": state.get("steps", 0) + 1,
        "log": [*state.get("log", []), f"retrieved {len(citations)} SOP sections"],
    }


def lookup(state: AgentState) -> AgentState:
    """Ground in system-of-record data. TODO (2.7): call via MCP client instead of direct import."""
    brk = state["brk"]
    return {
        "trade": tools.get_trade(brk.trade_id),
        "ssi": tools.get_ssi(brk.counterparty_id),
        "steps": state.get("steps", 0) + 1,
        "log": [*state.get("log", []), "looked up trade and SSI"],
    }
