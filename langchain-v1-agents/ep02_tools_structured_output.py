"""Episode 02 — @tool Functions & Guaranteed Pydantic response_format.

Video: https://youtu.be/Uaf-HxzOlko
"""
from typing import Literal

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from pydantic import BaseModel, Field

load_dotenv()

CUSTOMERS = {
    "acme.io": {"plan": "Enterprise", "region": "us-east", "mrr": 4800},
    "globex.dev": {"plan": "Pro", "region": "eu-west", "mrr": 499},
}


@tool
def get_customer_account(domain: str) -> str:
    """Look up a customer's subscription plan, region, and MRR by company domain.

    Args:
        domain: Bare company domain such as 'acme.io'.
    """
    account = CUSTOMERS.get(domain.lower().strip())
    if not account:
        return f"No account found for domain '{domain}'. Ask the user to confirm."
    return f"Plan: {account['plan']}, Region: {account['region']}, MRR: ${account['mrr']}/mo"


@tool
def check_failed_payments(domain: str) -> str:
    """Check whether the customer has recent failed payment events."""
    if domain.lower().strip() == "acme.io":
        return "2 failed invoice attempts in the last 48 hours (INV-2041)."
    return "No failed payments on file."


class TicketTriage(BaseModel):
    customer_domain: str = Field(description="Company domain extracted from ticket")
    priority: Literal["P0", "P1", "P2", "P3"] = Field(description="Urgency level")
    assigned_team: Literal["billing", "technical_support", "account_management"]
    summary: str = Field(description="One-sentence summary of the core issue")


if __name__ == "__main__":
    model = init_chat_model(
        "google_genai:gemini-2.5-flash-lite",
        temperature=0.0,
        timeout=60,
    )
    agent = create_agent(
        model=model,
        tools=[get_customer_account, check_failed_payments],
        system_prompt="You are a support triage agent.",
        response_format=TicketTriage,
    )
    result = agent.invoke({
        "messages": [{
            "role": "user",
            "content": "Hi, this is Maya from acme.io. Our dashboard says subscription suspended!",
        }]
    })
    triage = result["structured_response"]
    print(triage.priority)
    print(triage.assigned_team)
    print(triage.model_dump_json(indent=2))
