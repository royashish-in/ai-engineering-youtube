"""Episode 07 — Automated Agent Evaluations in LangSmith.

Video: https://youtu.be/x9y-2_Q_SRE
Requires: LANGSMITH_TRACING=true and LANGSMITH_API_KEY in .env
"""
from dotenv import load_dotenv
from langsmith import Client

from ep06_langgraph_router import app

load_dotenv()

DATASET_NAME = "support-router-golden-v1"
EXAMPLES = [
    {"inputs": {"message": "How do I rotate my API key?"}, "outputs": {"expected_department": "tech"}},
    {"inputs": {"message": "Please refund invoice INV-401."}, "outputs": {"expected_department": "billing"}},
]


def ensure_dataset(client: Client) -> None:
    if not client.has_dataset(dataset_name=DATASET_NAME):
        ds = client.create_dataset(dataset_name=DATASET_NAME, description="Golden router test cases")
        client.create_examples(dataset_id=ds.id, examples=EXAMPLES)


def target(inputs: dict) -> dict:
    res = app.invoke({"messages": [{"role": "user", "content": inputs["message"]}]})
    return {"department": res["department"]}


def exact_department(run, example) -> dict:
    return {"key": "exact_department", "score": int(run.outputs["department"] == example.outputs["expected_department"])}


if __name__ == "__main__":
    client = Client()
    ensure_dataset(client)
    results = client.evaluate(
        target,
        data=DATASET_NAME,
        evaluators=[exact_department],
        experiment_prefix="baseline",
    )
    print(results)
