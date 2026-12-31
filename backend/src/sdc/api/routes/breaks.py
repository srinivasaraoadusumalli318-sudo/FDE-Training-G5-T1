import json

from fastapi import APIRouter, Depends

from sdc.agent.triage import triage_break
from sdc.api.deps import get_llm
from sdc.config import get_settings
from sdc.llm import LLMClient
from sdc.models import Break, TriageResult

router = APIRouter(prefix="/breaks", tags=["breaks"])


@router.get("")
def list_breaks() -> list[Break]:
    """Sample breaks from the synthetic data pack. TODO: real break feed (S3 / EventBridge)."""
    path = get_settings().data_dir / "breaks.jsonl"
    lines = path.read_text().splitlines()
    return [Break.model_validate(json.loads(line)) for line in lines if line.strip()]


@router.post("/triage")
def triage(brk: Break, llm: LLMClient = Depends(get_llm)) -> TriageResult:
    return triage_break(brk, llm)
