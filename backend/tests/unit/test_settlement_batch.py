import pytest

from sdc.integrations.settlement_batch import (
    BatchInstruction,
    parse_response_file,
    render_batch_file,
)


def test_roundtrip():
    ins = BatchInstruction("B-1", "T-1", "CP-1", "amend_ssi", approved_by="analyst-7")
    rows = parse_response_file(render_batch_file([ins]))
    assert rows == [
        {
            "break_id": "B-1",
            "trade_id": "T-1",
            "counterparty_id": "CP-1",
            "action": "amend_ssi",
            "approved_by": "analyst-7",
        }
    ]


def test_refuses_unapproved_write():
    with pytest.raises(ValueError, match="unapproved"):
        render_batch_file([BatchInstruction("B-1", "T-1", "CP-1", "amend_ssi", approved_by="")])
