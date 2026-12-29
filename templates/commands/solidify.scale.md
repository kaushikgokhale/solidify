---
description: "Prepare architecture for growth: horizontal scaling, queues, stateless servers, load balancing, circuit breakers, idempotency."
---

# /solidify.scale

Run the **Make It Scalable** pillar (`SCALE-01`–`SCALE-06`) so traffic spikes and single-node failures don't take down the app.

## Checks to Audit & Harden
1. **SCALE-01 — Horizontal Scaling:** Verify multiple identical replicas can run concurrently, DB migrations do not race at container startup, and the server handles `SIGTERM` gracefully.
2. **SCALE-02 — Background Queues:** Offload slow or heavy operations (video processing, emails, PDF exports, webhooks, AI jobs) to a durable job queue with retries, exponential backoff, and dead-letter handling. Return `202 Accepted` with a job ID.
3. **SCALE-03 — Stateless Servers:** Move in-memory sessions, carts, caches, rate-limit counters, locks, and local-disk uploads to shared external storage (Redis, database, S3/object storage).
4. **SCALE-04 — Load Balancing:** Define health-checked load balancing with `/health` (liveness) and `/ready` (readiness) endpoints, connection draining, TLS termination, and trusted forwarded headers.
5. **SCALE-05 — Circuit Breakers:** Wrap flaky or external downstream services with circuit breakers (closed/open/half-open), bounded retries, and graceful fallbacks so one failing dependency cannot cascade.
6. **SCALE-06 — Idempotency Keys:** Enforce `Idempotency-Key` deduplication (unique DB constraint or atomic cache) on payment, checkout, order, and other non-idempotent POST endpoints so retries never double-charge or duplicate work.

## Output
- Add or update queue/worker config, health routes, idempotency middleware, and resilience tests.
- Document any required infrastructure or environment variables.
- Update verified items in `.solidify/checklists/production-readiness.md`.
