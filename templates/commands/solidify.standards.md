---
description: "Define or update project production standards, SLOs, and non-negotiable launch guardrails."
---

# /solidify.standards

Establish the project's persistent production memory in `.solidify/memory/` (Solidify's equivalent of Spec Kit's `.specify/memory/`).

## Inputs & Prerequisites
- Read `.solidify/config.json` (note `include_polish` and enabled `pillars`).
- Read `.solidify/memory/standards.md`, `.solidify/memory/architecture.md`, and `.solidify/memory/decisions.md` (falling back to `.solidify/templates/` if missing).
- If Spec Kit is present, read `.specify/memory/constitution.md` (and `.specify/constitution.md` if used) so standards align without contradicting project principles.

## Instructions
1. **Inspect the repository** before asking the user anything:
   - Manifests & runtimes (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, lockfiles).
   - Data layer (ORM, migrations, DB engines, caching, queues, object storage).
   - Auth & security setup (password hashing, session/JWT/cookie config, middleware, `.env.example`, `.gitignore`).
   - Delivery & ops (Dockerfile, Compose, Kubernetes/Terraform/Fly/Vercel/Render configs, CI workflows, backup scripts, telemetry/logging setup).
   - Testing setup (unit/integration/E2E suites and test scripts).
2. **Propose inferred values and ask one concise batch of questions** only for what cannot be inferred from the repo:
   - Expected traffic/scale (launch vs 6 months) and deployment regions/replicas.
   - Data sensitivity and compliance scope (e.g., PII, payments/PCI, healthcare/HIPAA, internal-only).
   - Target availability/SLO numbers and any on-call/RTO/RPO expectations.
   - Any checks the user explicitly wants waived or marked `N/A` (with owner and expiry date).
3. **Write concrete, testable memory files** under `.solidify/memory/`, replacing **every** `[PROJECT_NAME]` and `TBD` placeholder:
   - **`.solidify/memory/standards.md`** — service profile, SLOs, non-negotiables, UX/polish bar, and exceptions.
   - **`.solidify/memory/architecture.md`** — stack, database, cache, queues, object storage, hosting, LB, CI/CD, backups, telemetry, and critical user journeys.
   - **`.solidify/memory/decisions.md`** — log any explicit risk waivers or architectural trade-offs with owner and expiry date.
   - **Service Profile:** app name, stack, deployment target, data sensitivity, expected scale.
   - **SLOs & Performance Targets:** API p95 latency (and hot cached read target), 5xx error rate, availability, LCP, CLS, and explicit outbound HTTP connect/read timeouts.
   - **Non-Negotiable Security Bar:** Argon2id policy (or documented bcrypt/scrypt migration path), zero client/git secrets, server-side RBAC + ownership, parameterized SQL, rate limiting (`429` + `Retry-After`), and secure cookie attributes.
   - **Scalability & Reliability Bar:** stateless servers, durable background queues, circuit breakers, `Idempotency-Key` enforcement, automated off-instance backups with restore cadence, structured JSON logs + tracing, and automated rollback triggers.
   - **UX & Design Polish Bar:** loading/empty/error/responsive/reduced-motion baselines; include Design Polish expectations only when `include_polish` is enabled in `.solidify/config.json`.
   - **Out of Scope / Explicit Exceptions:** record every waived or `N/A` check using `[CHECK-ID] — Reason — Owner — Revisit/Expiry Date`.
4. **Verify no placeholders remain:** run `solidify validate .` if the CLI is available and confirm there are no warnings about `[PROJECT_NAME]` or `TBD` in `.solidify/memory/`.
5. **Summarize** what was inferred vs confirmed, any documented exceptions, and any open decisions.

## Guardrails
- Do not modify application source code during this command.
- Do not silently soften or waive launch-critical checks (`SEC-01`–`SEC-06`, `SCALE-06`, `REL-01`, `REL-05`); require an explicit, user-approved exception with owner and expiry date.
- Avoid vague targets like "fast", "scalable", or "secure" — use measurable thresholds.
- Never copy secret values from `.env` or configs into `.solidify/memory/`.

## Next Step
Recommend running `/solidify.audit` next (or `/solidify.audit secure` for a security-first sprint).
