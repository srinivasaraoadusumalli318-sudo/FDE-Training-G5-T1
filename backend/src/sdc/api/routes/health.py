from fastapi import APIRouter

from sdc import __version__
from sdc.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    return {"status": "ok", "version": __version__, "stub_llm": get_settings().use_stub_llm}
