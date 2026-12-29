"""Episode 05 — Connecting LangChain v1.x to Live & Local MCP Servers.

Video: https://youtu.be/h_tHfOsaHfY
"""
import asyncio
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter

load_dotenv()


def build_adapters():
    http_adapter = MCPAdapter("https://docs.langchain.com/mcp")
    stdio_adapter = MCPAdapter(Path(__file__).parent / "ep05_local_mcp_server.py")
    multi_adapter = MCPAdapter({
        "mcpServers": {
            "docs": {"url": "https://docs.langchain.com/mcp"},
            "ops": {"command": "python", "args": [str(Path(__file__).parent / "ep05_local_mcp_server.py")]},
        }
    })
    return http_adapter, stdio_adapter, multi_adapter


async def main() -> None:
    async with MCPAdapter("https://docs.langchain.com/mcp") as adapter:
        tools = await adapter.list_tools()
        agent = create_agent(model="google_genai:gemini-2.5-flash-lite", tools=tools)
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": "How do I add short-term memory?"}]}
        )
        print(result["messages"][-1].content_blocks)


if __name__ == "__main__":
    asyncio.run(main())
