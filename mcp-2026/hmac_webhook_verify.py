"""Production webhook guardrail for MCP Events (SEP-3415) subscribers.

Verifies HMAC-SHA256 signatures, checks sender allowlists, and deduplicates
event IDs before waking an LLM agent.

Video: https://youtu.be/Cda6iueNBCY
"""
import hashlib
import hmac


def verify_and_dedup_event(
    raw_body: bytes,
    signature_header: str,
    event_id: str,
    sender: str,
    *,
    shared_secret: str,
    allowed_senders: set[str],
    seen_event_ids: set[str],
) -> bool:
    if sender not in allowed_senders:
        raise PermissionError(f"Blocked unauthorized MCP event sender: {sender}")

    expected = hmac.new(shared_secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    provided = signature_header.removeprefix("sha256=").strip()
    if not hmac.compare_digest(expected, provided):
        raise PermissionError("Invalid HMAC signature on MCP event webhook")

    if event_id in seen_event_ids:
        return False  # Duplicate delivery — skip safely

    seen_event_ids.add(event_id)
    return True


if __name__ == "__main__":
    secret = "replace-with-env-secret"
    body = b'{"eventType":"github.workflow_run.failed","id":"evt_001"}'
    sig = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    seen: set[str] = set()
    print("First delivery accepted:", verify_and_dedup_event(body, sig, "evt_001", "ci-server", shared_secret=secret, allowed_senders={"ci-server"}, seen_event_ids=seen))
    print("Replay accepted:", verify_and_dedup_event(body, sig, "evt_001", "ci-server", shared_secret=secret, allowed_senders={"ci-server"}, seen_event_ids=seen))
