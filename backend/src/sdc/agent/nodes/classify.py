from sdc.agent.state import AgentState
from sdc.agent.triage import triage_break
from sdc.llm import LLMClient


def classify(state: AgentState, *, llm: LLMClient) -> AgentState:
    result = triage_break(state["brk"], llm)
    return {
        "triage": result,
        "steps": state.get("steps", 0) + 1,
        "log": [*state.get("log", []), f"classified {result.break_type} ({result.confidence:.2f})"],
    }
