# MCP 2026 — Model Context Protocol

Companion code for the complete **MCP 2026** YouTube playlist: **https://www.youtube.com/playlist?list=PLDt_opEZGj4c**

| Video | File | Description |
|---|---|---|
| [MCP Events (SEP-3415) Explained](https://youtu.be/Cda6iueNBCY) | [`sep3415_events_client.ts`](./sep3415_events_client.ts) | `events/subscribe` + opaque-cursor `events/poll` client reference |
| [MCP Events (SEP-3415) Explained](https://youtu.be/Cda6iueNBCY) | [`hmac_webhook_verify.py`](./hmac_webhook_verify.py) | Production HMAC-SHA256 webhook signature & replay/idempotency guard |
| [MCP Events Live Terminal Demo](https://youtu.be/nhTUiT3qcP8) | [`mcp_events_local_demo.py`](./mcp_events_local_demo.py) | Offline stdlib simulator for `events/list`, cursor catch-up, `nextPollMs` & HMAC signing |
| [FastMCP Stateless HTTP Build](https://youtu.be/moi23w0heOc) | [`fastmcp4_stateless_server.py`](./fastmcp4_stateless_server.py) · [`fastmcp4_client.py`](./fastmcp4_client.py) | Horizontally scalable `stateless_http=True` ASGI server (`uvicorn --workers 4`) + async `fastmcp.Client` |
| [MCP 2026 Spec Short](https://youtube.com/shorts/KpFdLYryV30) · [Events Short](https://youtube.com/shorts/xMlJdVGW8Lg) | [`fastmcp_server_stub.py`](./fastmcp_server_stub.py) | Minimal stateless FastMCP server starter |

> **Versions Covered:** MCP Core `2026-07-28` · MCP Events `SEP-3415` Final (`io.modelcontextprotocol/events`) · Claude Code beta (`CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1`) · FastMCP Stateless HTTP (`stateless_http=True`)
