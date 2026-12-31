from sdc.tools import get_ssi, get_trade


def test_get_trade_found():
    trade = get_trade("T-1001")
    assert trade is not None
    assert trade["counterparty_id"] == "CP-001"


def test_get_trade_missing():
    assert get_trade("T-NOPE") is None


def test_get_ssi_found():
    assert get_ssi("CP-002")["custodian_bic"] == "BETAGB2LXXX"
