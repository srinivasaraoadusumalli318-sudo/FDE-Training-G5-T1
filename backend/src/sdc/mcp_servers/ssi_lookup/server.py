"""Read-only SSI lookup MCP server (increment 2.7). Run: ``uv run sdc-mcp-ssi``.

SSI data is classified confidential: keep responses minimal and never log account numbers.
"""

from mcp.server.mcpserver import MCPServer

from sdc import tools

mcp = MCPServer("sdc-ssi-lookup")


@mcp.tool()
def get_ssi(counterparty_id: str) -> dict | None:
    """Look up the standing settlement instructions held for a counterparty (e.g. 'CP-001').

    Returns custodian BIC, account, currency and last-updated date.
    Read-only. Returns null if the counterparty is unknown.
    """
    return tools.get_ssi(counterparty_id)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
