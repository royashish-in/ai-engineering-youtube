"""Production-ready Stateless HTTP FastMCP Server (2026 official pattern).

Run directly:
    python fastmcp4_stateless_server.py

Or scale horizontally behind Uvicorn workers (no sticky sessions required):
    uvicorn fastmcp4_stateless_server:app --host 0.0.0.0 --port 8000 --workers 4
"""
from fastmcp import FastMCP

mcp = FastMCP("OrdersStatelessMCP")


@mcp.tool()
def get_order_status(order_id: str) -> dict:
    """Look up order status statelessly with zero server-side socket affinity."""
    sample = {
        "ORD-101": {"status": "shipped", "carrier": "DHL", "eta_days": 2},
        "ORD-202": {"status": "processing", "carrier": "pending", "eta_days": 4},
    }
    return sample.get(order_id.upper(), {"status": "not_found", "order_id": order_id})


# ASGI app for multi-worker Uvicorn / Gunicorn / Kubernetes deployment
app = mcp.http_app(stateless_http=True)


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
        stateless_http=True,
    )
