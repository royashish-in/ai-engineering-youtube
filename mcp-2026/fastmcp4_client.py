"""Async client calling the stateless FastMCP HTTP server."""
import asyncio

from fastmcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        tools = await client.list_tools()
        print("Discovered tools:", [t.name for t in tools])

        result = await client.call_tool("get_order_status", {"order_id": "ORD-101"})
        print("Tool result:", result)


if __name__ == "__main__":
    asyncio.run(main())
