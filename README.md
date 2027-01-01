# AI Engineering — YouTube Companion Code

Runnable code, architectures, schemas, and production configs featured across **Roy Ashish (`@iamroyashish`)** YouTube playlists and Shorts.

Every folder maps 1:1 to a YouTube playlist so you can jump straight from a video timestamp to working code.

---

## Playlists & Code Index

| Playlist / Series | Folder | Live Videos |
|---|---|---|
| **AI Engineering Foundations (2027)** | [`ai-engineering-foundations-2027/`](./ai-engineering-foundations-2027/) | [Playlist](https://www.youtube.com/playlist?list=PLGRqlMIu8C2E) (Ep 01–Ep 02) |
| **Build Real AI Agents with LangChain v1.x (2026 Edition)** | [`langchain-v1-agents/`](./langchain-v1-agents/) | [Playlist](https://www.youtube.com/playlist?list=PLEhvFz2kkv90) (Ep 01–Ep 08) |
| **MCP 2026 — Model Context Protocol** | [`mcp-2026/`](./mcp-2026/) | [Playlist](https://www.youtube.com/playlist?list=PLDt_opEZGj4c) · [SEP-3415 Deep Dive](https://youtu.be/Cda6iueNBCY) |
| **CCAP v1.1 (CCAR-P) in 2 Minutes — All 7 Exam Domains** | [`ccap-v1-architect/`](./ccap-v1-architect/) | [Playlist](https://www.youtube.com/playlist?list=PLXQQXJ7F9uXo) (Ep 01–Ep 07 Live!) |
| **AI Dev Shorts (2026)** | [`ai-dev-shorts/`](./ai-dev-shorts/) | [Playlist](https://www.youtube.com/playlist?list=PLT9VJy3IyqFY) |
| **CLI Agents 2026 Benchmarks & Acceptance Tests** | [`cli-agents-2026/`](./cli-agents-2026/) | [Full Breakdown](https://youtu.be/jMftS7ZbOjM) · [CLI Showdown Short](https://youtube.com/shorts/OK51BJlCJWw) |

---

## Quick Start

```bash
git clone https://github.com/royashish-in/ai-engineering-youtube.git
cd ai-engineering-youtube
```

Each series folder is self-contained with its own `README.md`, setup commands, and `.env.example` where API keys are required. **Never commit real API keys.**

## Repository Conventions
- **Zero secrets:** All samples read credentials from environment variables.
- **Exact video grounding:** Every uploaded video description deep-links straight to the matching file in this repository.
- **Modern APIs only:** All LangChain examples target `langchain v1.x` (`create_agent`, `ToolRuntime`, `response_format`, `langchain.mcp.MCPAdapter`).

## License
MIT
