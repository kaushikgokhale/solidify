# Production Readiness Checklist

> Track every gate from spec to production. Checked automatically by `solidify validate` and `solidify status`.
> Mark items `- [x]` only after verifying evidence or tests.

## 1. Make It Fast (`/solidify.fast`)
- [ ] **FAST-01** Redis Caching — hot read paths cached with TTL and invalidation (`p95 <= 50ms`)
- [ ] **FAST-02** Debounce Search — search inputs debounced (250–400ms) with stale request cancellation
- [ ] **FAST-03** Lazy-Load Images — below-the-fold images use `loading="lazy"` (hero stays eager)
- [ ] **FAST-04** Images to WebP — large photos converted to WebP/AVIF with responsive sizing
- [ ] **FAST-05** Paginate Results — API list endpoints enforce default limit & hard max cap
- [ ] **FAST-06** Fix N+1 Queries — list endpoints execute constant DB queries via joins/batching
- [ ] **FAST-07** Brotli Compression — HTML/CSS/JS/JSON served with Brotli (+ gzip fallback)

## 2. Make It Look Good (`/solidify.ux`)
- [ ] **UX-01** Skeleton Loaders — layout-matched skeletons for async views (>150ms)
- [ ] **UX-02** Optimistic UI — instant updates with rollback on low-risk mutations
- [ ] **UX-03** Stop Layout Shifts — explicit dimensions/aspect ratios reserve space (`CLS < 0.1`)
- [ ] **UX-04** Responsive Layouts — clean UX from `360px` mobile to `1440px+` desktop
- [ ] **UX-05** Empty States — helpful zero-data and no-results screens with primary CTA
- [ ] **UX-06** Page Transitions — smooth transform/opacity transitions honoring `prefers-reduced-motion`

## 3. Make It Secure (`/solidify.secure`)
- [ ] **SEC-01** Argon2id Hashing — passwords hashed with Argon2id (never plaintext/MD5/SHA-1)
- [ ] **SEC-02** Hide API Keys — private keys strictly server-side, `.env` gitignored, zero leaks
- [ ] **SEC-03** Add RBAC (Roles) — server-side role & ownership checks on every protected route
- [ ] **SEC-04** Stop SQL Injection — parameterized queries / safe ORM only across codebase
- [ ] **SEC-05** Rate Limiting — `429` rate limiting on auth, write, and expensive endpoints
- [ ] **SEC-06** Secure Cookies — auth/session cookies set `HttpOnly`, `Secure`, and `SameSite`

## 4. Make It Scalable (`/solidify.scale`)
- [ ] **SCALE-01** Horizontal Scaling — runs cleanly on N>=2 replicas with graceful SIGTERM shutdown
- [ ] **SCALE-02** Background Queues — heavy work offloaded to durable async queue with retries/DLQ
- [ ] **SCALE-03** Stateless Servers — zero node-local sessions, carts, locks, or uploads
- [ ] **SCALE-04** Load Balancing — health-checked load balancing with `/health` and `/ready` probes
- [ ] **SCALE-05** Circuit Breakers — flaky external dependencies isolated with fail-fast & fallback
- [ ] **SCALE-06** Idempotency Keys — payment/order POST routes deduplicate `Idempotency-Key`

## 5. Make It Reliable (`/solidify.reliable`)
- [ ] **REL-01** Automatic Backups — scheduled off-instance backups with tested restore runbook
- [ ] **REL-02** Structured Logs — JSON logs with request correlation IDs and secret redaction
- [ ] **REL-03** Trace Requests — OpenTelemetry distributed tracing across app, auth, and DB
- [ ] **REL-04** API Timeouts — explicit connect/read timeouts on outbound API & DB clients
- [ ] **REL-05** Integration Tests — CI integration tests cover critical flows (login, core, pay)
- [ ] **REL-06** Auto Rollbacks — automated deploy rollback & backward-compatible DB migrations
- [ ] **REL-07** Watch p95 Latency — p95/p99 latency histograms & 5xx alert thresholds configured

## 6. Make It Polished — Optional (`/solidify.polish`)
- [ ] **POLISH-01** Visual Hierarchy — one clear focal headline and one primary button above the fold
- [ ] **POLISH-02** 12-Column Grid — consistent container, gutters, and responsive grid alignment
- [ ] **POLISH-03** Type Scale — disciplined 3–5 size typographic scale across UI tokens
- [ ] **POLISH-04** One Accent Color — calm neutral surfaces with a single primary brand accent
- [ ] **POLISH-05** Depth / Hero Visual — optional glass/3D/WebGL hero with lazy load & static fallback
- [ ] **POLISH-06** Staggered Reveal — restrained text entrance animation respecting reduced motion
- [ ] **POLISH-07** Scroll-Linked Motion — smooth scroll choreography preserving WCAG contrast
- [ ] **POLISH-08** Micro-Interactions — crisp hover, `:focus-visible`, active, and loading feedback
