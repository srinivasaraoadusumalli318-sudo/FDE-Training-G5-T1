from langgraph.types import Command

from sdc.agent.graph import build_graph
from sdc.rag.retriever import LocalKeywordRetriever
from tests.conftest import FakeLLM, triage_json

CFG = {"configurable": {"thread_id": "t1"}}


def _graph(confidence=0.9):
    return build_graph(
        llm=FakeLLM(triage_json(confidence=confidence)), retriever=LocalKeywordRetriever()
    )


def test_graph_pauses_before_any_action(ssi_break):
    graph = _graph()
    graph.invoke({"brk": ssi_break, "steps": 0, "log": []}, CFG)
    snapshot = graph.get_state(CFG)
    assert snapshot.next == ("approve",)
    assert "outcome" not in snapshot.values


def test_approve_path_actions(ssi_break):
    graph = _graph()
    graph.invoke({"brk": ssi_break, "steps": 0, "log": []}, CFG)
    final = graph.invoke(Command(resume={"decision": "approve"}), CFG)
    assert final["outcome"] == "actioned"


def test_edit_path_replaces_draft(ssi_break):
    graph = _graph()
    graph.invoke({"brk": ssi_break, "steps": 0, "log": []}, CFG)
    final = graph.invoke(Command(resume={"decision": "edit", "draft_message": "New text"}), CFG)
    assert final["proposal"].draft_message == "New text"
    assert final["outcome"] == "actioned"


def test_reject_path_does_not_act(ssi_break):
    graph = _graph()
    graph.invoke({"brk": ssi_break, "steps": 0, "log": []}, CFG)
    final = graph.invoke(Command(resume={"decision": "reject"}), CFG)
    assert final["outcome"] == "rejected"
    assert "action queued" not in final["log"]


def test_low_confidence_escalates_without_approval(ssi_break):
    final = _graph(confidence=0.2).invoke({"brk": ssi_break, "steps": 0, "log": []}, CFG)
    assert final["escalated"] is True
    assert final["outcome"] == "escalated"
