"""CCAP Domain 1 (18%) — Deterministic Idempotency at the Tool Boundary.

Video: https://youtu.be/io-b_CcmSYc
"""
from dataclasses import dataclass, field


@dataclass
class InMemoryStateStore:
    _store: dict[str, dict] = field(default_factory=dict)

    def get(self, key: str) -> dict | None:
        return self._store.get(key)

    def set(self, key: str, value: dict, ttl_sec: int = 86400) -> None:
        self._store[key] = value


class MockBillingAPI:
    def __init__(self) -> None:
        self.calls = 0

    def refund(self, order_id: str, amount_cents: int, idempotency_key: str) -> dict:
        self.calls += 1
        return {"status": "refunded", "order_id": order_id, "amount_cents": amount_cents, "key": idempotency_key}


state_store = InMemoryStateStore()
billing_api = MockBillingAPI()


def execute_refund(order_id: str, amount_cents: int, task_id: str) -> dict:
    # Deterministic key prevents duplicate payouts on agent retries
    idem_key = f"refund:{order_id}:{task_id}"
    if cached := state_store.get(idem_key):
        return cached

    result = billing_api.refund(
        order_id=order_id,
        amount_cents=amount_cents,
        idempotency_key=idem_key,
    )
    state_store.set(idem_key, result, ttl_sec=86400)
    return result


if __name__ == "__main__":
    first = execute_refund("ORD-1001", 4900, "task-42")
    retry = execute_refund("ORD-1001", 4900, "task-42")
    print("First:", first)
    print("Retry:", retry)
    print("Billing API call count (should be 1):", billing_api.calls)
