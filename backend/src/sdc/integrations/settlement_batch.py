"""Legacy Settlement Core integration (increment 3.4).

Settlement Core has NO API: a flat batch file goes in (cut-off 18:00 IST) and a response
file comes back. Only approved instructions may be written here (no autonomous writes).
"""

from __future__ import annotations

import csv
import io
from dataclasses import asdict, dataclass

BATCH_COLUMNS = ["break_id", "trade_id", "counterparty_id", "action", "approved_by"]


@dataclass(frozen=True)
class BatchInstruction:
    break_id: str
    trade_id: str
    counterparty_id: str
    action: str
    approved_by: str  # four-eyes: must be a human approver ID


def render_batch_file(instructions: list[BatchInstruction]) -> str:
    for ins in instructions:
        if not ins.approved_by:
            raise ValueError(f"{ins.break_id}: refusing to write an unapproved instruction")
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=BATCH_COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(asdict(i) for i in instructions)
    return buf.getvalue()


def parse_response_file(content: str) -> list[dict[str, str]]:
    """TODO: agree the response format with the core system owner."""
    return list(csv.DictReader(io.StringIO(content)))
