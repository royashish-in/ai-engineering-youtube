# CLI Agents 2026 — Operator Cheat Sheet & POC Acceptance Tests

Verified reference notes (Dec 25, 2026) comparing:
- **Claude Code** `v2.1.358` (Windows Git Bash auto-mode `rm` safety check, `-p` headless CI, MCP parameter rules)
- **OpenAI Codex CLI** `0.180.0` (`codex exec --effort` FinOps control, `/export` transcripts, Bedrock/Vertex support)
- **GitHub Copilot CLI** `v1.0.129 GA` (`/add-dir <dir> --save` persistent multi-repo folder access, multi-account sandbox preservation)

Related Videos:
- **Full Architecture Breakdown:** https://youtu.be/jMftS7ZbOjM
- **CLI Showdown Short:** https://youtube.com/shorts/OK51BJlCJWw

## Quick Commands

```bash
# GitHub Copilot CLI v1.0.129 GA — persistent multi-repo access
/add-dir ../shared-lib --save

# Claude Code v2.1.358 — doctor & bounded headless CI
claude doctor
claude -p "Review staged diff for security issues" --allowedTools "Read,Grep" --max-turns 5

# OpenAI Codex CLI 0.180.0 — cloud/headless FinOps run
codex exec --cloud --effort medium --json "Fix failing unit test in tests/auth/"
```

## Enterprise POC Acceptance Checklist
1. **Boundary Safety:** Confirm external path deletions (`rm`) and secret file reads (`.env`) are blocked in auto/headless mode.
2. **Multi-Repo Persistence:** Confirm shared library folder permissions persist across sessions without broad home-dir grants.
3. **CI FinOps Controls:** Verify per-job effort/turn caps and JSON exit codes work inside automated runners.
4. **Observability:** Verify token, latency, and tool-call logs export cleanly to your OTel/managed gateway.
