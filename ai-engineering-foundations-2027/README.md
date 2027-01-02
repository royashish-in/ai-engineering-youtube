# AI Engineering Foundations (2027)

Companion runnable code for the **[AI Engineering Foundations (2027)](https://www.youtube.com/playlist?list=PLGRqlMIu8C2E)** YouTube playlist.

## Episodes & Files

| Episode | YouTube | Companion Files |
|---|---|---|
| **Ep 1:** How LLMs Actually Work: Attention, KV Cache & Cost Math | https://youtu.be/XyQvqGXUgE0 | [`causal_attention.py`](./causal_attention.py) · [`verify_kv_math.py`](./verify_kv_math.py) |
| **Ep 2:** AI Engineering 2026 → 2027: What Died, What Won & What to Learn Next | https://youtu.be/7XvyP7OcRRQ | Cross-links across [`../langchain-v1-agents/`](../langchain-v1-agents/), [`../mcp-2026/`](../mcp-2026/), and [`../ccap-v1-architect/`](../ccap-v1-architect/) |
| **Ep 3 (Part 1/4):** Why AI Lock-In Isn't Model Weights (2027 Guide) | https://youtu.be/RJQfVo3qxrs *(Jan 3, 19:30 IST)* | [`vendor_lockin/`](./vendor_lockin/) (`AGENTS.md`, `llm_port.py`, `eval_harness.py`, `golden_evals.jsonl`) |
| **Ep 3 (Part 2/4):** AGENTS.md + Stateless MCP: Escape AI Lock-In | https://youtu.be/Rf6SIdwwGQc *(Jan 5, 19:30 IST)* | [`vendor_lockin/AGENTS.md`](./vendor_lockin/AGENTS.md) |
| **Ep 3 (Part 3/4):** Hide Every LLM SDK Behind One Python Protocol | https://youtu.be/gcfMNq4YOpA *(Jan 7, 19:30 IST)* | [`vendor_lockin/llm_port.py`](./vendor_lockin/llm_port.py) |
| **Ep 3 (Part 4/4):** Why Switching LLMs Without Evals Breaks Prod | https://youtu.be/b-OQ2NsRUaA *(Jan 10, 19:30 IST)* | [`vendor_lockin/eval_harness.py`](./vendor_lockin/eval_harness.py) · [`golden_evals.jsonl`](./vendor_lockin/golden_evals.jsonl) |

## Run Locally

```bash
pip install numpy
python3 causal_attention.py
python3 verify_kv_math.py
```

> **Note:** In Ep 1's video overlay, the naive prefill/decode loop summed `2001..3000` (`2,500,500`, `833.5x`). `verify_kv_math.py` computes the exact `2000..2999` sum (`2,499,500`, `833.17x`).
