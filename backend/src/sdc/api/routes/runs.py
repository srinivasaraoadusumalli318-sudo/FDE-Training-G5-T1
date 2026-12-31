"""Agent runs: start a run, it pauses at approval; post a decision to resume (2.8)."""

import uuid

from fastapi import APIRouter, Depends, HTTPException
from langgraph.types import Command

from sdc.api.deps import get_graph
from sdc.api.schemas import DecisionRequest, RunStatus
from sdc.models import Break

router = APIRouter(prefix="/runs", tags=["runs"])


def _status(graph, thread_id: str) -> RunStatus:
    snapshot = graph.get_state({"configurable": {"thread_id": thread_id}})
    if not snapshot.values:
        raise HTTPException(status_code=404, detail="run not found")
    v = snapshot.values
    return RunStatus(
        thread_id=thread_id,
        status="awaiting_approval" if snapshot.next else "done",
        triage=v.get("triage"),
        proposal=v.get("proposal"),
        outcome=v.get("outcome"),
        log=v.get("log", []),
    )


@router.post("", status_code=201)
def start_run(brk: Break, graph=Depends(get_graph)) -> RunStatus:
    thread_id = str(uuid.uuid4())
    graph.invoke({"brk": brk, "steps": 0, "log": []}, {"configurable": {"thread_id": thread_id}})
    return _status(graph, thread_id)


@router.get("/{thread_id}")
def get_run(thread_id: str, graph=Depends(get_graph)) -> RunStatus:
    return _status(graph, thread_id)


@router.post("/{thread_id}/decision")
def decide(thread_id: str, body: DecisionRequest, graph=Depends(get_graph)) -> RunStatus:
    current = _status(graph, thread_id)
    if current.status != "awaiting_approval":
        raise HTTPException(status_code=409, detail="run is not awaiting approval")
    graph.invoke(
        Command(resume=body.model_dump(mode="json")), {"configurable": {"thread_id": thread_id}}
    )
    return _status(graph, thread_id)
