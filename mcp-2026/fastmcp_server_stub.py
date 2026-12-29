"""Minimal stateless FastMCP server starter.

Related Shorts:
  - https://youtube.com/shorts/KpFdLYryV30
  - https://youtube.com/shorts/xMlJdVGW8Lg
"""
from fastmcp import FastMCP

mcp = FastMCP("StatusBridge")


@mcp.tool()
def get_service_health(service: str) -> dict:
    """Return current synthetic health status for an engineering service."""
    return {"service": service, "status": "healthy", "stateless": True}


if __name__ == "__main__":
    mcp.run()
