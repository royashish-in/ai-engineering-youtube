"""Episode 05 — Minimal Local FastMCP Server (stdio transport).

Video: https://youtu.be/h_tHfOsaHfY
"""
from fastmcp import FastMCP

mcp = FastMCP("TeamOps")


@mcp.tool()
def get_oncall_engineer(service: str) -> str:
    """Return the primary on-call engineer for a given service name."""
    roster = {"payments": "Aarav", "search": "Elena"}
    return roster.get(service.lower().strip(), "No entry found.")


if __name__ == "__main__":
    mcp.run()
