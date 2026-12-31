"""Runtime settings. Every value comes from env vars prefixed ``SDC_`` (or a local .env).

No secrets are hard-coded here: AWS credentials come from the standard boto3 chain.
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/src/sdc/config.py -> repo root is 3 levels up from this package dir
REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SDC_", env_file=".env", extra="ignore")

    aws_region: str = "us-east-1"
    bedrock_model_id: str = "us.anthropic.claude-haiku-4-5-20251001-v1:0"
    knowledge_base_id: str | None = None

    # When true, the LLM client returns canned responses so the app and tests run offline.
    use_stub_llm: bool = True

    # Agent safety bounds (increment 2.6: step budget, clean termination).
    max_agent_steps: int = 12
    min_confidence_for_auto_propose: float = 0.7

    # Synthetic data pack (Appendix B). Never point this at real client data.
    data_dir: Path = REPO_ROOT / "data" / "sample"

    cors_origins: list[str] = ["http://localhost:5173"]
    langfuse_host: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
