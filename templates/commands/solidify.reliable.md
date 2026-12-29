---
description: "Harden reliability & observability: backups, structured logs, OpenTelemetry, timeouts, integration tests, rollbacks, p95 latency."
---

# /solidify.reliable

Run the **Make It Reliable** pillar (`REL-01`–`REL-07`) so data is safe, failures are obvious, and bad releases recover fast.

## Checks to Audit & Harden
1. **REL-01 — Automatic Backups:** Codify or document scheduled off-instance encrypted backups, retention policy (daily/weekly), and a tested step-by-step restore runbook.
2. **REL-02 — Structured Logs:** Replace ad-hoc `print`/`console.log` statements with structured JSON logging containing `timestamp`, `level`, `service`, `request_id`, and `event`, with PII/token redaction.
3. **REL-03 — Trace Requests:** Add OpenTelemetry tracing propagating trace context across HTTP handlers, auth middleware, outbound APIs, queues, and database queries so slow hops stand out immediately.
4. **REL-04 — API Timeouts:** Set explicit connect/read timeouts on every outbound HTTP client, SDK call, and DB pool (e.g. `3–10s` for APIs), plus clear user-facing retry UX when requests time out.
5. **REL-05 — Integration Tests:** Add automated CI integration tests covering critical end-to-end journeys (e.g., signup/login, core create/read flow, checkout/payment + failure cases).
6. **REL-06 — Auto Rollbacks:** Configure CI/CD smoke/health checks with automated rollback triggers on bad deploys, and ensure DB migrations follow backward-compatible expand-contract patterns.
7. **REL-07 — Watch p95 Latency:** Track per-route latency histograms (`p95`/`p99`) and `5xx` error rates — never rely on averages alone. Define SLO alert thresholds and notification routing.

## Output
- Implement logging, tracing, timeouts, tests, and CI/rollback updates.
- Verify the integration suite passes locally before marking `REL-05` complete.
- Update verified items in `.solidify/checklists/production-readiness.md`.
