"""Read-only lookup tools over the synthetic data pack (increment 2.2).

These start as local functions; the MCP servers in ``sdc.mcp_servers`` expose the same
functions so the agent can reach them over MCP (increment 2.7).
"""

from __future__ import annotations

import csv
from functools import cache
from pathlib import Path
from typing import Any

from sdc.config import get_settings


@cache
def _load_csv(path: Path, key: str) -> dict[str, dict[str, Any]]:
    with path.open(newline="") as f:
        return {row[key]: row for row in csv.DictReader(f)}


def get_trade(trade_id: str, data_dir: Path | None = None) -> dict[str, Any] | None:
    """Return the booked trade for ``trade_id`` or None if not found."""
    data_dir = data_dir or get_settings().data_dir
    return _load_csv(data_dir / "trades.csv", "trade_id").get(trade_id)


def get_ssi(counterparty_id: str, data_dir: Path | None = None) -> dict[str, Any] | None:
    """Return standing settlement instructions for ``counterparty_id`` or None."""
    data_dir = data_dir or get_settings().data_dir
    return _load_csv(data_dir / "ssi.csv", "counterparty_id").get(counterparty_id)
