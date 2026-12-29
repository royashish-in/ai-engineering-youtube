"""Episode 03 — Short-Term Memory, Enterprise Middleware & Human-in-the-Loop.

Video: https://youtu.be/HYwjwUg0lc0
"""
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    HumanInTheLoopMiddleware,
    PIIMiddleware,
    SummarizationMiddleware,
    ToolRetryMiddleware,
    after_model,
    before_model,
)
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

load_dotenv()


@tool
def fetch_invoice(invoice_id: str) -> str:
    """Look up the status of an invoice by ID."""
    return f"Invoice {invoice_id}: PAID ($4,800.00)"


@tool
def send_email(recipient: str, subject: str, body: str) -> str:
    """Send an external email notification (protected by human approval)."""
    return f"Email sent to {recipient} with subject '{subject}'."


@before_model
def log_before_model(state, runtime):
    msg_count = len(state["messages"])
    print(f"[middleware] Calling model with {msg_count} messages...")
    return None


@after_model
def log_after_model(state, runtime):
    last = state["messages"][-1]
    print(f"[middleware] Model returned tool calls: {bool(getattr(last, 'tool_calls', None))}")
    return None


if __name__ == "__main__":
    agent = create_agent(
        model="google_genai:gemini-2.5-flash-lite",
        tools=[fetch_invoice, send_email],
        checkpointer=InMemorySaver(),
        middleware=[
            SummarizationMiddleware(trigger=("tokens", 4000), keep=("messages", 10)),
            PIIMiddleware("email", strategy="redact", apply_to_input=True),
            ToolRetryMiddleware(max_retries=3, tools=["fetch_invoice"], retry_on=(TimeoutError,)),
            HumanInTheLoopMiddleware(interrupt_on={"send_email": True}),
            log_before_model,
            log_after_model,
        ],
    )

    config = {"configurable": {"thread_id": "approval-demo-1"}}
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Email finance@acme.io that INV-2041 is paid."}]},
        config,
    )
    if "__interrupt__" in result:
        print("Paused for approval:", result["__interrupt__"])
        final = agent.invoke(
            Command(resume={"decisions": [{"type": "approve"}]}),
            config,
        )
        print(final["messages"][-1].content_blocks)
    else:
        print(result["messages"][-1].content_blocks)
