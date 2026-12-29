# Build Real AI Agents with LangChain v1.x (2026 Edition)

Companion code for the 8-episode YouTube playlist: **https://www.youtube.com/playlist?list=PLEhvFz2kkv90**

## Episode Map

| Ep | Video | Code | Key APIs |
|---|---|---|---|
| **Ep 01** | [First v1.x Agent](https://youtu.be/lCb6YMu_UY0) | [`ep01_first_agent.py`](./ep01_first_agent.py) | `create_agent`, model-agnostic strings |
| **Ep 02** | [Tools & Structured Output](https://youtu.be/Uaf-HxzOlko) | [`ep02_tools_structured_output.py`](./ep02_tools_structured_output.py) | `@tool`, `init_chat_model`, Pydantic `response_format` |
| **Ep 03** | [Memory, Streaming & Middleware](https://youtu.be/HYwjwUg0lc0) | [`ep03_memory_middleware.py`](./ep03_memory_middleware.py) | `InMemorySaver`, `PIIMiddleware`, `HumanInTheLoopMiddleware`, `Command(resume=...)` |
| **Ep 04** | [Agentic RAG](https://youtu.be/5yzflEQaXY8) | [`ep04_agentic_rag.py`](./ep04_agentic_rag.py) + [`docs/`](./docs/) | `RecursiveCharacterTextSplitter`, `InMemoryVectorStore`, retrieval `@tool` |
| **Ep 05** | [MCP & External Tools](https://youtu.be/h_tHfOsaHfY) | [`ep05_mcp_client.py`](./ep05_mcp_client.py) + [`ep05_local_mcp_server.py`](./ep05_local_mcp_server.py) | `langchain.mcp.MCPAdapter`, `FastMCP` |
| **Ep 06** | [LangGraph Multi-Agent Router](https://youtu.be/rfbyDUO_II4) | [`ep06_langgraph_router.py`](./ep06_langgraph_router.py) | `StateGraph`, conditional routing, HITL billing branch |
| **Ep 07** | [LangSmith Observability & Evals](https://youtu.be/x9y-2_Q_SRE) | [`ep07_langsmith_evals.py`](./ep07_langsmith_evals.py) + [`langgraph.json`](./langgraph.json) | `LANGSMITH_TRACING`, `client.evaluate()` |
| **Ep 08** | [Production Research & Ops Capstone](https://youtu.be/I-R_nMDnqOo) | [`ep08_capstone_agent.py`](./ep08_capstone_agent.py) | Full composition: MCP + RAG + Middleware + Pydantic + HITL |

## Setup with `uv`

```bash
cd langchain-v1-agents
uv python pin 3.11
uv init --no-workspace
uv add langchain langgraph langsmith langchain-google-genai langchain-text-splitters langchain-community pypdf fastmcp python-dotenv pydantic
cp .env.example .env
# Add your GOOGLE_API_KEY (or swap to OPENAI_API_KEY / ANTHROPIC_API_KEY)
```

Run any episode directly:
```bash
uv run python ep01_first_agent.py
```

> **Note:** Two small typos visible in early slides (`ep05` missing closing `)` on `ainvoke` and `ep07` missing closing `)` on `invoke`) are corrected here so every script parses and runs cleanly.
