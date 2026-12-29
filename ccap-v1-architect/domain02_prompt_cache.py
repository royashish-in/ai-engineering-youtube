"""CCAP Domain 2 (13%) — Prompt Caching Prefix Stability Pattern."""
import json
from datetime import datetime, timezone

STABLE_POLICY_AND_SCHEMA_DOCS = (
    "You are an enterprise support architect. Follow refund policy v4.2 strictly. "
    "Always cite exact invoice IDs and never invent SLA numbers."
)


def build_cached_payload(user_query: str) -> dict:
    utc_iso = datetime.now(timezone.utc).isoformat()
    return {
        "model": "claude-sonnet-4-6",
        "system": [
            {
                "type": "text",
                "text": STABLE_POLICY_AND_SCHEMA_DOCS,
                "cache_control": {"type": "ephemeral"},  # Static prefix cached!
            }
        ],
        "messages": [
            # Volatile per-request metadata & user input stay AFTER cache breakpoint
            {"role": "user", "content": f"now={utc_iso}\nquery={user_query}"}
        ],
    }


if __name__ == "__main__":
    print(json.dumps(build_cached_payload("What is the Enterprise refund window?"), indent=2))
