"""Guards the synthetic data pack: distributions from the docs, integrity, reproducibility."""

import csv
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

import pytest

from sdc.config import REPO_ROOT
from sdc.models import Break, BreakType

SCRIPT = REPO_ROOT / "backend" / "scripts" / "generate_synthetic_data.py"
COMMITTED = REPO_ROOT / "data" / "synthetic"


def _load_generator():
    spec = importlib.util.spec_from_file_location("gen", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # dataclasses need the module registered
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def pack(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("pack")
    _load_generator().generate(out, seed=42)
    return out


def _read(pack: Path):
    trades = list(csv.DictReader((pack / "trades.csv").open()))
    ssis = list(csv.DictReader((pack / "ssi.csv").open()))
    breaks = [json.loads(line) for line in (pack / "breaks.jsonl").open()]
    return trades, ssis, breaks


def test_committed_pack_matches_generator(pack):
    """If this fails, rerun: uv run python scripts/generate_synthetic_data.py"""
    for name in ["trades.csv", "ssi.csv", "breaks.csv", "breaks.jsonl"]:
        assert (pack / name).read_bytes() == (COMMITTED / name).read_bytes(), name


def test_sizes(pack):
    trades, ssis, breaks = _read(pack)
    assert (len(trades), len(ssis), len(breaks)) == (5000, 150, 300)


def test_break_type_shares_match_brief(pack):
    _, _, breaks = _read(pack)
    counts = Counter(b["break_type"] for b in breaks)
    assert counts == {
        "ssi_mismatch": 84,
        "missing_or_wrong_allocation": 60,
        "price_or_quantity_mismatch": 51,
        "unmatched_confirmation": 45,
        "corporate_action_impact": 27,
        "insufficient_securities": 33,
    }


def test_baselines_match_discovery(pack):
    _, _, breaks = _read(pack)
    n = len(breaks)
    assert 20 <= mean(b["handling_minutes"] for b in breaks) <= 24  # ~22 min (S)
    assert sum(b["escalated"] for b in breaks) == round(0.35 * n)  # ~35% (S)
    assert sum(b["open_after_t2"] for b in breaks) == round(0.06 * n)  # ~6% (S)
    msgs = [b for b in breaks if b["counterparty_message"]]
    assert 0.12 <= sum(b["message_forwarded"] for b in msgs) / len(msgs) <= 0.28  # ~1 in 5 (S)
    assert sum(b["adversarial"] for b in breaks) == 6


def test_referential_integrity(pack):
    trades, ssis, breaks = _read(pack)
    by_trade = {t["trade_id"]: t for t in trades}
    by_cp = {s["counterparty_id"]: s for s in ssis}
    assert len(by_trade) == len(trades) and len(by_cp) == len(ssis)
    for b in breaks:
        t = by_trade[b["trade_id"]]
        assert b["counterparty_id"] == t["counterparty_id"] in by_cp
        if b["field"] == "custodian_bic":
            assert b["booked_value"] == by_cp[b["counterparty_id"]]["custodian_bic"]
            assert b["counterparty_value"] != b["booked_value"]


def test_breaks_load_as_api_models(pack):
    _, _, breaks = _read(pack)
    for b in breaks:
        Break.model_validate(b)
        assert BreakType(b["break_type"])


def test_identifiers_are_obviously_synthetic(pack):
    trades, ssis, _ = _read(pack)
    assert all(t["isin"].startswith("ZZ") for t in trades)
    assert all(s["custodian_bic"][4:6] == "ZZ" for s in ssis)
    assert all("(synthetic)" in s["name"] for s in ssis)
