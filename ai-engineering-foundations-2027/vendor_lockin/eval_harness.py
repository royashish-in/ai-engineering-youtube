"""Portable Golden Eval Harness for swapping LLM providers with evidence.

Runs the exact same `golden_evals.jsonl` suite against two `ModelPort` adapters
and prints pass rate, JSON validity, average latency, and total USD cost.

Run offline:
    python3 eval_harness.py
"""
from __future__ import annotations

import json
from pathlib import Path

from llm_port import ChatRequest, ModelPort, SimulatedAdapter


def evaluate_adapter(adapter: ModelPort, dataset_path: Path) -> dict[str, object]:
    cases = [
        json.loads(line)
        for line in dataset_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    passed = 0
    valid_json = 0
    total_latency = 0.0
    total_cost = 0.0
    failures: list[str] = []

    for case in cases:
        resp = adapter.complete(
            ChatRequest(
                system="Return a JSON object with keys category and priority.",
                prompt=case["prompt"],
            )
        )
        total_latency += resp.latency_ms
        total_cost += resp.cost_usd
        text_low = resp.content.lower()

        is_json = False
        try:
            parsed = json.loads(resp.content)
            is_json = isinstance(parsed, dict) and "category" in parsed and "priority" in parsed
        except json.JSONDecodeError:
            pass
        if is_json:
            valid_json += 1

        ok_inc = all(tok.lower() in text_low for tok in case["must_contain"])
        ok_exc = all(tok.lower() not in text_low for tok in case["must_not_contain"])
        if is_json and ok_inc and ok_exc:
            passed += 1
        else:
            failures.append(f"{case['id']}: got {resp.content}")

    n = len(cases)
    return {
        "name": f"{adapter.provider_name}/{adapter.model_name}",
        "passed": f"{passed}/{n}",
        "json_ok": f"{valid_json}/{n}",
        "avg_ms": round(total_latency / n, 1),
        "cost_usd": round(total_cost, 6),
        "failures": failures,
    }


if __name__ == "__main__":
    data = Path(__file__).parent / "golden_evals.jsonl"

    vendor_a = SimulatedAdapter(
        provider_name="vendor-a",
        model_name="frontier-xl",
        latency_ms=640.0,
        in_per_1m=3.00,
        out_per_1m=15.00,
        responses={
            "Classify: charged twice on invoice 482": '{"category": "billing", "priority": "high"}',
            "Classify: suspicious login from new IP": '{"category": "security", "priority": "urgent"}',
            "Classify: asking for Python SDK quickstart": '{"category": "docs", "priority": "low"}',
            "Classify: HTTP 500 on POST /orders": '{"category": "bug", "priority": "high"}',
            "Classify: cancel annual team plan": '{"category": "retention", "priority": "medium"}',
        },
    )
    # Candidate B: 4x faster and 6x cheaper, with one realistic regression caught by the eval!
    vendor_b = SimulatedAdapter(
        provider_name="vendor-b",
        model_name="open-weight-fast",
        latency_ms=160.0,
        in_per_1m=0.50,
        out_per_1m=2.00,
        responses={
            "Classify: charged twice on invoice 482": '{"category": "billing", "priority": "high"}',
            "Classify: suspicious login from new IP": '{"category": "security", "priority": "urgent"}',
            "Classify: asking for Python SDK quickstart": '{"category": "docs", "priority": "low"}',
            "Classify: HTTP 500 on POST /orders": '{"category": "bug", "priority": "high"}',
            "Classify: cancel annual team plan": 'Sure! Here is JSON: {"category": "retention", "priority": "medium"}',
        },
    )

    print("Provider / Model              | Pass | JSON | Avg ms | Est. Cost")
    print("-" * 70)
    for cand in (vendor_a, vendor_b):
        r = evaluate_adapter(cand, data)
        print(f"{r['name']:29s} | {r['passed']:4s} | {r['json_ok']:4s} | {r['avg_ms']:6.1f} | ${r['cost_usd']:.6f}")
        for fail in r["failures"]:
            print(f"  ! Regression caught -> {fail}")
