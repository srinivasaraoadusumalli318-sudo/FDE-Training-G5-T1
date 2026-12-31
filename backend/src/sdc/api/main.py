"""FastAPI front door for the ops console. Run: ``uv run sdc-api``."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from sdc import __version__
from sdc.agent.graph import build_graph
from sdc.api.routes import breaks, health, runs
from sdc.config import get_settings
from sdc.llm import LLMClient, get_llm_client
from sdc.observability.tracing import configure_logging


def create_app(llm: LLMClient | None = None) -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="Settlement Desk Copilot", version=__version__)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.state.llm = llm or get_llm_client(settings)
    app.state.graph = build_graph(llm=app.state.llm)

    app.include_router(health.router, prefix="/api")
    app.include_router(breaks.router, prefix="/api")
    app.include_router(runs.router, prefix="/api")
    return app


def run() -> None:
    import uvicorn

    configure_logging()
    uvicorn.run("sdc.api.main:create_app", factory=True, host="127.0.0.1", port=8000, reload=True)
