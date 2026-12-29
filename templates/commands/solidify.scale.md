---
description: "Prepare architecture for growth: horizontal scaling, queues, stateless servers, load balancing, circuit breakers, idempotency."
---

# /solidify.scale

Run the **Make It Scalable** pillar (`SCALE-01`–`SCALE-06`) so traffic spikes, retries, and single-node failures do not take down the application.

## Arguments & Scope
- Optional arguments: target path/module, specific check IDs (e.g., `SCALE-04 SCALE-06`), or `audit-only` (report findings with `file:line` without editing code).
- Read `.solidify/memory/standards.md` first for expected scale, replica count, deployment target, and any `N/A` exceptions.

## Discovery & Baseline
1. Run `solidify audit . --pillar scale` (if the CLI is available) as an initial signal — statelessness, graceful shutdown, and idempotency require careful code review.
2. Inspect server bootstrap/shutdown hooks, Dockerfile/Compose/Kubernetes/PaaS manifests, reverse proxy/ingress configs, session/cache/upload/cron code, background workers, third-party API clients, and payment/order/mutation routes.

## Checks to Audit & Harden
1. **SCALE-01 — Horizontal Scaling:**
   - Ensure multiple identical replicas can run concurrently with zero startup race conditions (run DB migrations as a dedicated release step or behind advisory locks, never unguarded in every app boot).
   - Handle `SIGTERM`/`SIGINT` gracefully: stop accepting new connections, drain in-flight requests and worker jobs within the orchestrator grace period, and close DB/Redis/queue pools cleanly.
   - Guard scheduled/cron jobs so multiple replicas do not run the same job simultaneously.
2. **SCALE-02 — Background Queues:**
   - Offload slow or bursty work (emails, PDF/CSV exports, video/image processing, webhooks, AI/LLM calls, bulk imports) to a durable job queue with bounded concurrency, retries, exponential backoff with jitter, and dead-letter queue (DLQ) visibility.
   - Return `202 Accepted` with a job ID (and status endpoint where needed), and design job handlers to be **idempotent** in case of at-least-once delivery.
3. **SCALE-03 — Stateless Servers:**
   - Move in-memory sessions, carts, caches, rate-limit counters, distributed locks, and WebSocket pub/sub state to shared external stores (Redis, Postgres, or managed service).
   - Move user uploads/exports off local disk to object storage (S3/R2/GCS) using signed URLs and clean up any ephemeral `/tmp` scratch files.
4. **SCALE-04 — Load Balancing:**
   - Configure health-checked load balancing with **distinct** endpoints: `/health` (liveness — fast, no external DB call that causes restart storms) and `/ready` (readiness — verifies critical dependencies like DB/Redis before receiving traffic).
   - Configure connection draining, TLS termination, trusted proxy settings for `X-Forwarded-For` / `X-Forwarded-Proto` (avoid trusting arbitrary client headers), and safe proxy/app timeout ordering.
5. **SCALE-05 — Circuit Breakers:**
   - Wrap flaky or critical third-party downstream calls with circuit breakers (Closed / Open / Half-Open), explicit failure thresholds, cool-down timers, and graceful fallbacks so one degraded dependency cannot exhaust workers and cascade.
   - Keep per-attempt timeouts shorter than overall request budgets, add jittered backoff only on **safe/idempotent** calls, and log state transitions.
6. **SCALE-06 — Idempotency Keys:**
   - Enforce `Idempotency-Key` deduplication on payments, checkout, order creation, refunds, and other non-idempotent POST mutations so double-clicks and network retries never duplicate charges or records.
   - Back keys with an atomic unique DB constraint or Redis lock + stored response replay; scope keys by tenant/user + endpoint, reject reused keys with mismatched request payloads (`409` or `422`), handle concurrent in-flight duplicates safely, and define sensible TTL/retention.

## Verification & Output
- Unless running in `audit-only` mode, add/update health routes, graceful shutdown hooks, queue/worker configs, circuit-breaker wrappers, or idempotency middleware minimally and idiomatically.
- Add tests covering `/health` vs `/ready`, duplicate `Idempotency-Key` replay and payload mismatch, circuit-breaker open/half-open/fallback transitions, and idempotent job retry handling.
- Document every new infrastructure dependency or environment variable (names only, never secret values) in `.env.example` and your summary.
- Update only fully verified checks in `.solidify/checklists/production-readiness.md`, keeping the exact `- [x] **SCALE-XX**` syntax.
- Summarize changes, test results, and any infra/provisioning steps still required outside code.
