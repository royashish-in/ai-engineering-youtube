"""Episode 08 — Full-Stack Production Research & Ops Assistant Capstone.

Video: https://youtu.be/I-R_nMDnqOo
"""
import asyncio
from typing import Literal

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    HumanInTheLoopMiddleware,
    PIIMiddleware,
    SummarizationMiddleware,
    ToolRetryMiddleware,
)
from langchain.mcp import MCPAdapter
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from pydantic import BaseModel, Field

load_dotenv()

MODEL_NAME = "google_genai:gemini-2.5-flash-lite"


class ResearchBrief(BaseModel):
    answer: str = Field(description="Clear technical answer")
    sources: list[str] = Field(description="Cited URLs or files")
    confidence: Literal["high", "medium", "low"]
    follow_up_action: str = Field(description="Recommended engineering next step")


@tool
def search_internal_docs(query: str) -> str:
    """Search internal runbooks and architecture docs."""
    return "Runbook rb-checkout-latency: scale read replicas and inspect slow SQL queries."


@tool
def open_ops_ticket(severity: str, summary: str) -> str:
    """Open an operations incident ticket (gated by HITL approval)."""
    return f"Created {severity} ticket: {summary}"


async def main() -> None:
    async with MCPAdapter("https://docs.langchain.com/mcp") as adapter:
        mcp_tools = await adapter.list_tools()
        research_agent = create_agent(
            model=MODEL_NAME,
            tools=[search_internal_docs, open_ops_ticket, *mcp_tools],
            checkpointer=InMemorySaver(),
            middleware=[
                SummarizationMiddleware(model=MODEL_NAME, trigger=("tokens", 4000)),
                PIIMiddleware("email", strategy="redact"),
                ToolRetryMiddleware(max_retries=2, backoff_factor=2.0),
                HumanInTheLoopMiddleware(interrupt_on={"open_ops_ticket": True}),
            ],
            response_format=ResearchBrief,
        )

        cfg = {"configurable": {"thread_id": "capstone-ops-1"}}
        res = await research_agent.ainvoke(
            {"messages": [{"role": "user", "content": "Open a P1 ticket for checkout latency."}]},
            cfg,
        )
        if "__interrupt__" in res:
            final = await research_agent.ainvoke(
                Command(resume={"decisions": [{"type": "approve"}]}),
                cfg,
            )
            print(final["structured_response"].model_dump_json(indent=2))
        else:
            print(res["structured_response"].model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
