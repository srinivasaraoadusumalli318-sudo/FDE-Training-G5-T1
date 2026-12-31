"""Read-only trade lookup MCP server (increment 2.7). Run: ``uv run sdc-mcp-trade``."""

from mcp.server.mcpserver import MCPServer

from sdc import tools

mcp = MCPServer("sdc-trade-lookup")


@mcp.tool()
def get_trade(trade_id: str) -> dict | None:
    """Look up a booked trade by its trade ID (e.g. 'T-1001').

    Returns counterparty, ISIN, side, quantity, price, trade and settlement dates.
    Read-only: this tool never modifies a trade. Returns null if the ID is unknown.
    """
    return tools.get_trade(trade_id)


def main() -> None:
    mcp.run()  # stdio transport


if __name__ == "__main__":
    main()
