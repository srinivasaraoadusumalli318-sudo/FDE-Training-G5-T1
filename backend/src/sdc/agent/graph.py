"""Agent graph (increment 2.6). Mirrors the reference graph in docs (Appendix A2):

intake -> classify -> [escalate | retrieve_sop -> lookup -> propose -> approve] -> [act] -> log
"""

from __future__ import annotations

from functools import partial

from langgraph.checkpoint.base import BaseCheckpointSaver
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from sdc.agent import nodes
from sdc.agent.state import AgentState
from sdc.config import get_settings
from sdc.llm import LLMClient, get_llm_client
from sdc.models import ApprovalDecision
from sdc.rag.retriever import Retriever, get_retriever


def _after_classify(state: AgentState) -> str:
    s = get_settings()
    if state.get("steps", 0) >= s.max_agent_steps:
        return "escalate"
    if state["triage"].confidence < s.min_confidence_for_auto_propose:
        return "escalate"
    return "retrieve_sop"


def _after_approve(state: AgentState) -> str:
    return "log" if state.get("decision") is ApprovalDecision.REJECT else "act"


def build_graph(
    llm: LLMClient | None = None,
    retriever: Retriever | None = None,
    checkpointer: BaseCheckpointSaver | None = None,
):
    llm = llm or get_llm_client()
    retriever = retriever or get_retriever()

    g = StateGraph(AgentState)
    g.add_node("intake", nodes.intake)
    g.add_node("classify", partial(nodes.classify, llm=llm))
    g.add_node("escalate", nodes.escalate)
    g.add_node("retrieve_sop", partial(nodes.retrieve_sop, retriever=retriever))
    g.add_node("lookup", nodes.lookup)
    g.add_node("propose", nodes.propose)
    g.add_node("approve", nodes.approve)
    g.add_node("act", nodes.act)
    g.add_node("log", nodes.log_decision)

    g.add_edge(START, "intake")
    g.add_edge("intake", "classify")
    g.add_conditional_edges("classify", _after_classify, ["escalate", "retrieve_sop"])
    g.add_edge("retrieve_sop", "lookup")
    g.add_edge("lookup", "propose")
    g.add_edge("propose", "approve")
    g.add_conditional_edges("approve", _after_approve, ["act", "log"])
    g.add_edge("act", "log")
    g.add_edge("escalate", "log")
    g.add_edge("log", END)

    # InMemorySaver is fine locally; swap for AgentCore Memory / a durable saver in Sprint 3.
    return g.compile(checkpointer=checkpointer or InMemorySaver())
