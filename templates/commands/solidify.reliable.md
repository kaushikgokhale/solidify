---
description: "Harden reliability & observability: backups, structured logs, OpenTelemetry, timeouts, integration tests, rollbacks, p95 latency."
---

# /solidify.reliable

Run the **Make It Reliable** pillar (`REL-01`–`REL-07`) so data survives failures, incidents are diagnosable in seconds, and bad releases recover fast.

## Arguments & Scope
- Optional arguments: target path/module, specific check IDs (e.g., `REL-02 REL-04`), or `audit-only` (report findings with `file:line` without editing code).
- Read `.solidify/memory/standards.md` first for availability/latency/timeout SLOs, RTO/RPO goals, and any documented exceptions.

## Discovery & Baseline
1. Run `solidify audit . --pillar reliable` (if the CLI is available) as an initial signal — remember the heuristic passes `REL-05` if *any* test files exist even without critical-flow integration tests, so inspect the tests directly.
2. Inspect backup scripts/IaC & runbooks, logger setup & `print`/`console.log` calls, tracing/OTel bootstrap, every outbound HTTP/SDK/DB client & pool config, CI/CD deploy workflows, DB migration patterns, and metrics/alert definitions.

## Checks to Audit & Harden
1. **REL-01 — Automatic Backups:**
   - Codify or document scheduled off-instance, encrypted backups with explicit retention (e.g., daily + weekly/PITR), aligned with RPO/RTO targets.
   - Include a clear step-by-step **restore runbook** and verify it with a restore drill to a non-production database (backups are unverified until restored).
2. **REL-02 — Structured Logs:**
   - Replace ad-hoc `print`/`console.log` calls in runtime code with a structured JSON logger emitting `timestamp`, `level`, `service`, `request_id`/`trace_id`, `event`, and error details.
   - Propagate incoming correlation IDs (or generate UUIDs) across HTTP responses and background jobs; strictly redact PII, passwords, cookies, `Authorization` headers, API keys, and tokens.
3. **REL-03 — Trace Requests:**
   - Configure OpenTelemetry (or compatible exporter) propagating W3C trace context across HTTP handlers, auth middleware, outbound APIs, queues, and DB spans.
   - Use configurable exporter endpoint/sampling ratio, exclude noisy health-probe spans where helpful, and keep attribute cardinality bounded.
4. **REL-04 — API Timeouts:**
   - Set explicit, finite connect/read/pool-acquire timeouts on **every** outbound HTTP client (`fetch`, `axios`, `httpx`, `requests`, `http.Client`), third-party SDK, and DB connection pool (typically `3–10s` for APIs, aligned with `.solidify/memory/standards.md`).
   - Ensure internal timeouts are shorter than upstream load-balancer/gateway timeouts, clean up resources on cancellation, and surface clear user-facing retry UX on timeouts.
5. **REL-05 — Integration Tests:**
   - Add automated CI integration tests exercising real routing, middleware, auth, DB schema/transactions, and error handling across critical journeys (signup/login, core create/read/update flow, checkout/payment + failure cases).
   - Use an isolated test database/fixtures for determinism (no flaky shared state or external network calls) and wire the suite to block CI merges on failure.
6. **REL-06 — Auto Rollbacks:**
   - Configure CI/CD post-deploy smoke/health checks with automated rollback triggers on failure, plus clear manual rollback instructions.
   - Enforce backward-compatible **expand-contract** DB migrations so code rollback stays safe while schema changes roll out (never drop/rename live columns in the same deploy as code referencing them).
7. **REL-07 — Watch p95 Latency:**
   - Instrument per-route request duration **histograms** (`p50`/`p95`/`p99`) and `5xx` error rates — never rely on averages alone.
   - Normalize route labels (e.g., `/users/:id`, never raw UUIDs/emails) to avoid cardinality explosions; define sustained SLO alert thresholds, notification routing, and runbook links.

## Verification & Output
- Unless running in `audit-only` mode, implement logging, tracing, timeout, test, and CI/rollback improvements minimally and idiomatically.
- Run the integration test suite and lint/type checks locally; verify sample structured log output contains no redacted secrets and timeout tests fail fast instead of hanging.
- Clearly distinguish automated evidence from manual drills (e.g., cloud backup restore drill, alert pager test) — never mark `REL-01` verified without a confirmed backup + restore procedure.
- Update only fully verified checks in `.solidify/checklists/production-readiness.md`, keeping the exact `- [x] **REL-XX**` syntax.
- Summarize changes, test results, new observability/CI artifacts, and any manual follow-ups required.
