/**
 * MCP Events (SEP-3415 Final — io.modelcontextprotocol/events) client pattern.
 * Video: https://youtu.be/Cda6iueNBCY
 *
 * Opt in locally in Claude Code beta:
 *   export CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1
 */

export interface McpClientLike {
  request<T = unknown>(method: string, params: Record<string, unknown>): Promise<T>;
}

export interface SubscribeResponse {
  subscriptionId: string;
  initialCursor: string;
  expiresAt: string;
}

export interface PollResponse {
  events: Array<{ id: string; type: string; payload: Record<string, unknown> }>;
  nextCursor: string;
  nextPollMs: number;
}

export async function subscribeCiFailures(mcp: McpClientLike, callbackUrl: string) {
  const sub = await mcp.request<SubscribeResponse>("events/subscribe", {
    eventType: "github.workflow_run.failed",
    filter: { repo: "acme/payments", branch: "main" },
    callbackUrl,
    ttlSeconds: 3600,
  });

  // Catch up cleanly with the opaque server-defined cursor on reconnect
  const missed = await mcp.request<PollResponse>("events/poll", {
    cursor: sub.initialCursor,
  });

  return { sub, missed };
}
