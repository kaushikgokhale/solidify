# Production Standards — [PROJECT_NAME]

> Persistent production bar stored in `.solidify/memory/standards.md` (Solidify's equivalent of Spec Kit's `.specify/memory/constitution.md`). Define the non-negotiable standards that every hardening pass and pull request must satisfy.

## 1. Service Profile
- **Application / Repo:** `[PROJECT_NAME]`
- **Primary Stack:** `TBD` (e.g. Next.js, FastAPI, Postgres, Redis)
- **Deployment Target:** `TBD` (e.g. Fly.io, AWS ECS, Kubernetes, Vercel)
- **Data Sensitivity:** `TBD` (e.g. PII, payments, internal only)
- **Expected Scale (Launch / 6 mo):** `TBD`

## 2. SLOs & Performance Targets
- **API Latency (p95):** `<= 300ms` (hot cached reads `<= 50ms`)
- **Error Rate (5xx):** `< 0.1%`
- **Availability:** `99.9%`
- **Largest Contentful Paint (LCP):** `< 2.5s` on 4G mobile
- **Cumulative Layout Shift (CLS):** `< 0.1`
- **Default API Timeout:** `5s` outbound HTTP (`connect` + `read`)

## 3. Non-Negotiable Security Bar
- Passwords hashed exclusively with **Argon2id** (`m=65536 KiB, t>=2, p>=1`) or documented migration path.
- Zero private API keys or secrets in client bundles or git history.
- Server-side **RBAC + ownership** checks on every protected route (deny by default).
- Parameterized queries / safe ORM builders only — **zero dynamic SQL interpolation**.
- Rate limiting returning `429` on auth, write, search, and expensive endpoints.
- Session/auth cookies set with `HttpOnly`, `Secure`, and `SameSite=Lax|Strict`.

## 4. Scalability & Reliability Bar
- Stateless app servers (sessions, carts, uploads in external shared storage).
- Heavy tasks (> 500ms) offloaded to a durable background job queue with retries.
- Circuit breakers & bounded fallbacks around external dependencies.
- `Idempotency-Key` enforced on all payment/order/non-idempotent mutations.
- Daily automated off-instance backups with tested restore runbook.
- Structured JSON logs with correlation IDs + OpenTelemetry tracing.
- Automated rollback on failed deploy smoke/health checks.

## 5. UX & Design Polish Bar
- Skeleton loaders, empty states, optimistic UI where safe, and responsive layouts (`360px` to `1440px+`).
- Smooth transitions & motion always honor `prefers-reduced-motion: reduce`.
- Optional Design Polish (`/solidify.polish`): clear hierarchy, 12-column grid, 3-5 step type scale, one accent color, crisp `:focus-visible` and micro-interactions.

## 6. Out of Scope / Explicit Exceptions
- Document any check waived for the current milestone, with owner and expiry date.
  - `[CHECK-ID]` — Reason — Owner — Revisit Date
