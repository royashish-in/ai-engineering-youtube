# AGENTS.md — Portable Repository Rules (AAIF / Linux Foundation Open Standard)

> Any coding agent (Claude Code, OpenAI Codex CLI, GitHub Copilot CLI, Gemini CLI, Cursor)
> reads this single plain-Markdown file instead of locking context inside one vendor UI.

## Stack & Commands
- Python `3.11+` (stdlib-only offline demo; no mandatory API keys for tests)
- Run adapter router demo: `python3 llm_port.py`
- Run portable eval suite: `python3 eval_harness.py`

## Architecture Boundaries
1. Application logic imports **only** `ModelPort` from `llm_port.py` — never vendor SDKs directly.
2. Provider URLs, model names, and API key **env var names** live in config/environment variables.
3. No secrets committed to git; verify changes with `eval_harness.py` before switching models.
4. External tools and data connectors belong behind stateless MCP servers (spec `2026-07-28`), not vendor-specific plugins.

## Offboarding Rule
When finishing a task, record architectural decisions in plain Markdown (`README.md` or ADR files) so future models and engineers inherit the exact context with zero migration cost.
