"""Episode 06 — LangGraph Multi-Agent Support Router with HITL Approval.

Video: https://youtu.be/rfbyDUO_II4
"""
from typing import Literal

from dotenv import load_dotenv
from langchain.agents import AgentState, create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel

load_dotenv()


class RouterState(AgentState):
    department: Literal["billing", "tech"]


class RouteDecision(BaseModel):
    department: Literal["billing", "tech"]


@tool
def lookup_invoice(invoice_id: str) -> str:
    """Fetch invoice details by ID."""
    return f"Invoice {invoice_id}: $499.00 (status: paid)"


@tool
def issue_refund(invoice_id: str, amount_usd: float) -> str:
    """Issue a refund for an invoice (gated by human-in-the-loop middleware)."""
    return f"Refunded ${amount_usd:.2f} for {invoice_id}."


@tool
def search_api_docs(query: str) -> str:
    """Search developer API documentation."""
    return "Authenticate using Authorization: Bearer <API_TOKEN> over HTTPS."


classifier_llm = init_chat_model(
    "google_genai:gemini-2.5-flash-lite", temperature=0
).with_structured_output(RouteDecision)

billing_agent = create_agent(
    model="google_genai:gemini-2.5-flash-lite",
    tools=[lookup_invoice, issue_refund],
    system_prompt="You are a careful billing specialist.",
    middleware=[HumanInTheLoopMiddleware(interrupt_on={"issue_refund": True})],
)

tech_agent = create_agent(
    model="google_genai:gemini-2.5-flash-lite",
    tools=[search_api_docs],
    system_prompt="You are a concise developer support engineer.",
)


def classify_node(state: RouterState) -> dict:
    decision = classifier_llm.invoke(state["messages"])
    return {"department": decision.department}


def route_by_department(state: RouterState) -> str:
    return "billing_agent" if state["department"] == "billing" else "tech_agent"


workflow = (
    StateGraph(RouterState)
    .add_node("classify", classify_node)
    .add_node("billing_agent", billing_agent)
    .add_node("tech_agent", tech_agent)
    .add_edge(START, "classify")
    .add_conditional_edges("classify", route_by_department)
    .add_edge("billing_agent", END)
    .add_edge("tech_agent", END)
)

app = workflow.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    cfg_tech = {"configurable": {"thread_id": "ticket-tech-1"}}
    out1 = app.invoke(
        {"messages": [{"role": "user", "content": "How do I authenticate to your API?"}]},
        cfg_tech,
    )
    print(out1["messages"][-1].content_blocks)

    cfg_bill = {"configurable": {"thread_id": "ticket-bill-1"}}
    out2 = app.invoke(
        {"messages": [{"role": "user", "content": "Please refund $499 on INV-88."}]},
        cfg_bill,
    )
    print("Interrupted?", "__interrupt__" in out2)
