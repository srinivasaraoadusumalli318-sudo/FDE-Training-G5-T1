import asyncio

from sdc.mcp_servers.ssi_lookup.server import mcp as ssi_server
from sdc.mcp_servers.trade_lookup.server import mcp as trade_server


def _tools(server):
    return {t.name: t for t in asyncio.run(server.list_tools())}


def test_trade_server_exposes_get_trade():
    tools = _tools(trade_server)
    assert set(tools) == {"get_trade"}
    assert "Read-only" in tools["get_trade"].description


def test_ssi_server_exposes_get_ssi():
    assert set(_tools(ssi_server)) == {"get_ssi"}
