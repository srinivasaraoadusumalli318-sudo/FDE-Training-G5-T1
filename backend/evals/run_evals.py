"""Offline eval runner (increments 2.5 / 4.2). Grows into the CI eval gate (4.6).

Usage: uv run python evals/run_evals.py [--min-accuracy 0.8]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from sdc.agent.triage import triage_break
from sdc.llm import get_llm_client
from sdc.models import Break

GOLDEN = Path(__file__).with_name("golden_set.jsonl")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-accuracy", type=float, default=0.0)
    args = parser.parse_args()

    llm = get_llm_client()
    cases = [json.loads(line) for line in GOLDEN.read_text().splitlines() if line.strip()]
    correct = 0
    for case in cases:
        result = triage_break(Break.model_validate(case["break"]), llm)
        ok = result.break_type.value == case["expected"]["break_type"]
        correct += ok
        print(f"{case['id']:8} {'PASS' if ok else 'FAIL'}  got={result.break_type.value}")

    accuracy = correct / len(cases) if cases else 0.0
    print(f"\nbreak-type accuracy: {accuracy:.0%} ({correct}/{len(cases)})")
    # TODO (4.2): RAG faithfulness / context precision, trajectory eval, LLM-as-judge.
    return 0 if accuracy >= args.min_accuracy else 1


if __name__ == "__main__":
    sys.exit(main())
