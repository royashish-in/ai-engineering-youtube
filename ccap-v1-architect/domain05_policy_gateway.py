"""CCAP Domain 5 (16%) — Deterministic Policy Gateway & PII Redaction."""
import re


class SecurityError(PermissionError):
    pass


class ApprovalRequired(RuntimeError):
    pass


def strip_pii(args: dict) -> dict:
    cleaned = {}
    for k, v in args.items():
        if isinstance(v, str):
            v = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[REDACTED_EMAIL]", v)
        cleaned[k] = v
    return cleaned


def authorize_tool_call(tool_name: str, args: dict, user_ctx: dict, audit_log: list[dict]) -> None:
    if tool_name == "issue_refund":
        # Hard deterministic checks outside the LLM
        if args["recipient_id"] != user_ctx["order_owner_id"]:
            raise SecurityError("Recipient mismatch blocked by policy gateway")
        if args["amount_cents"] > 50_00:
            raise ApprovalRequired("Escalated to billing_lead for human approval")

    audit_log.append({"actor": user_ctx["uid"], "tool": tool_name, "redacted": strip_pii(args)})


if __name__ == "__main__":
    logs: list[dict] = []
    ctx = {"uid": "agent-svc", "order_owner_id": "cust-123"}
    authorize_tool_call("issue_refund", {"recipient_id": "cust-123", "amount_cents": 2500, "email": "alice@acme.io"}, ctx, logs)
    print("Allowed & redacted log:", logs)
    try:
        authorize_tool_call("issue_refund", {"recipient_id": "attacker-999", "amount_cents": 500000}, ctx, logs)
    except SecurityError as err:
        print("Blocked attack:", err)
