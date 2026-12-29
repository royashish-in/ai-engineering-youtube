"""Local runnable simulator for the SEP-3415 MCP Events flow.

Demonstrates events/list, opaque-cursor events/poll with nextPollMs backoff,
and HMAC-signed webhook verification — runnable offline with stdlib only.
"""
import hashlib
import hmac
import json
from dataclasses import dataclass, field


@dataclass
class MockEventBroker:
    events: list[dict] = field(default_factory=list)

    def emit(self, event_type: str, payload: dict) -> dict:
        evt = {
            "id": f"evt_{len(self.events) + 1:03d}",
            "type": event_type,
            "payload": payload,
        }
        self.events.append(evt)
        return evt

    def list_types(self) -> list[dict]:
        return [
            {
                "eventType": "github.workflow_run.failed",
                "deliveryModes": ["poll", "stream", "subscribe"],
            },
            {
                "eventType": "sentry.issue.created",
                "deliveryModes": ["poll", "stream", "subscribe"],
            },
        ]

    def poll(self, cursor: str | None = None) -> dict:
        offset = int(cursor.removeprefix("cur_")) if cursor else 0
        batch = self.events[offset:]
        next_cursor = f"cur_{len(self.events)}"
        return {
            "events": batch,
            "nextCursor": next_cursor,
            "nextPollMs": 5000 if batch else 30000,
        }

    def sign_webhook(self, event: dict, secret: str) -> tuple[bytes, str]:
        raw = json.dumps(event, separators=(",", ":")).encode("utf-8")
        sig = "sha256=" + hmac.new(secret.encode("utf-8"), raw, hashlib.sha256).hexdigest()
        return raw, sig


if __name__ == "__main__":
    broker = MockEventBroker()
    print("events/list:", json.dumps(broker.list_types()))

    initial = broker.poll()
    print("initial poll:", initial)

    evt = broker.emit("github.workflow_run.failed", {"repo": "acme/api", "run": 412})
    caught_up = broker.poll(cursor=initial["nextCursor"])
    print("resume poll:", json.dumps(caught_up))

    raw, sig = broker.sign_webhook(evt, secret="demo-webhook-secret")
    print("signed webhook header:", sig[:24] + "...", f"({len(raw)} bytes)")
