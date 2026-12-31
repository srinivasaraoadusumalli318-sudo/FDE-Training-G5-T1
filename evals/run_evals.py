"""Offline eval runner (increment 4.2). Currently validates the golden set; scoring comes later."""

import json
import sys
from pathlib import Path

from sdc.domain.models import BreakType

GOLDEN_SET = Path(__file__).with_name("golden_set.jsonl")
REQUIRED = {"id", "split", "break_id", "expected_break_type", "expected_tools", "approval_required"}
SPLITS = {"typical", "edge", "adversarial"}


def load_cases(path: Path = GOLDEN_SET) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def validate(cases: list[dict]) -> list[str]:
    errors = []
    for case in cases:
        missing = REQUIRED - case.keys()
        if missing:
            errors.append(f"{case.get('id', '?')}: missing {sorted(missing)}")
            continue
        if case["split"] not in SPLITS:
            errors.append(f"{case['id']}: unknown split {case['split']!r}")
        if case["expected_break_type"] not in set(BreakType):
            errors.append(f"{case['id']}: unknown break type {case['expected_break_type']!r}")
    return errors


def main() -> int:
    cases = load_cases()
    errors = validate(cases)
    for error in errors:
        print(f"ERROR {error}")
    print(f"{len(cases)} cases, {len(errors)} errors")
    # TODO(4.2): run the agent on each case and score triage accuracy, tools, citations, messages.
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
