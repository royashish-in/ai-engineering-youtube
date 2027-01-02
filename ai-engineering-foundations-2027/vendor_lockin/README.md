# Avoiding AI Vendor Lock-In: The 2027 Python Stack

Companion code for **AI and thinks** — *How to Avoid AI Vendor Lock-In: The 2027 Python Stack* (`AI Engineering Foundations (2027)`).

Zero mandatory dependencies and zero API keys required for the offline demos.

## Files

| File | Purpose |
| :--- | :--- |
| `llm_port.py` | Vendor-neutral `ModelPort` Python `Protocol`, `OpenAICompatibleAdapter`, offline `SimulatedAdapter`, and `ModelRouter` failover |
| `eval_harness.py` | Portable golden-eval runner comparing two candidate model adapters on pass rate, JSON validity, latency, and estimated USD cost |
| `golden_evals.jsonl` | 5-case ticket-classification regression dataset |
| `AGENTS.md` | Starter AAIF / Linux Foundation open-standard repository instructions for any coding agent |

## Run Locally (1 second, Python 3.11+)

```bash
python3 llm_port.py
python3 eval_harness.py
```

## Verified Standards & Baseline Versions (Jan 2027)
- `AGENTS.md` — Agentic AI Foundation (AAIF) / Linux Foundation founding open standard (Dec 9, 2025)
- Model Context Protocol (MCP) — stable specification `2026-07-28`
- Package Python floors: `pydantic-ai` (`3.11+`), `litellm` (`3.10+`), `openai` (`3.10+`)
