# CCAP Domain 6 (7%) — Phased Rollout & Day-2 Lifecycle Checklist

## Phase Gates
1. **Shadow Mode (Zero Risk):** Run model silently on live traffic; compare outputs vs. human baseline.
2. **Assisted HITL Pilot:** Agents draft responses/actions; humans approve and log corrections.
3. **Canary Rollout (5–10%):** Require numeric exit criteria:
   - Rubric accuracy `>= 95%`
   - P95 latency `< 3.0s`
   - Unit cost per resolved task within budget
   - Instant kill switch & deterministic fallback queue tested
4. **General Availability & Day-2 Ops:**
   - Feed escalated corrections into golden eval set weekly
   - Calendar model snapshot deprecation checks proactively
   - Maintain incident comms playbook for upstream API outages
