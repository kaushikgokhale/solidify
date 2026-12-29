# Solidify Pillars & 40-Check Reference

## 1. Make It Fast (`/solidify.fast`)

| ID | Check | Severity | Target |
| :--- | :--- | :---: | :--- |
| `FAST-01` | Redis Caching | high | Hot read `p95 <= 50ms` with cache-aside TTL & invalidation |
| `FAST-02` | Debounce Search | medium | `250–400ms` debounce + `AbortController` cancellation |
| `FAST-03` | Lazy-Load Images | medium | `loading="lazy"` below the fold; eager LCP hero |
| `FAST-04` | Images to WebP | medium | WebP/AVIF delivery with responsive sizing & explicit dimensions |
| `FAST-05` | Paginate Results | high | Default page size (`20–50`) and hard max cap (`<= 100`) |
| `FAST-06` | Fix N+1 Queries | high | Constant DB query count per list request via joins/batching |
| `FAST-07` | Brotli Compression | medium | Brotli (`br`) with gzip fallback for text/JSON `>= 1KB` |

## 2. Make It Look Good (`/solidify.ux`)

| ID | Check | Severity | Target |
| :--- | :--- | :---: | :--- |
| `UX-01` | Skeleton Loaders | medium | Layout-matched skeletons for async views `> 150ms` |
| `UX-02` | Optimistic UI | low | Immediate UI feedback + clean rollback on failure |
| `UX-03` | Stop Layout Shifts | high | Reserved image/ad/embed space (`CLS < 0.1`) |
| `UX-04` | Responsive Layouts | high | Zero horizontal overflow from `360px` to `1440px+` |
| `UX-05` | Empty States | medium | Clear message + primary CTA on all zero-result views |
| `UX-06` | Page Transitions | low | `150–300ms` transform/opacity with `prefers-reduced-motion` |

## 3. Make It Secure (`/solidify.secure`)

| ID | Check | Severity | Target |
| :--- | :--- | :---: | :--- |
| `SEC-01` | Argon2id Hashing | critical | Argon2id (`m=65536 KiB, t>=2, p>=1`) with salt |
| `SEC-02` | Hide API Keys | critical | Zero secrets in client bundles, public envs, or git |
| `SEC-03` | Add RBAC (Roles) | critical | Deny-by-default server-side role & ownership checks |
| `SEC-04` | Stop SQL Injection | critical | Parameterized queries / safe ORM builders everywhere |
| `SEC-05` | Rate Limiting | high | `429` + `Retry-After` on auth, write, and expensive APIs |
| `SEC-06` | Secure Cookies | critical | `HttpOnly`, `Secure`, `SameSite=Lax|Strict` |

## 4. Make It Scalable (`/solidify.scale`)

| ID | Check | Severity | Target |
| :--- | :--- | :---: | :--- |
| `SCALE-01` | Horizontal Scaling | high | Multi-replica safe boot + graceful `SIGTERM` shutdown |
| `SCALE-02` | Background Queues | high | Durable async queue with retries & dead-letter handling |
| `SCALE-03` | Stateless Servers | high | External shared store for sessions, carts, cache, uploads |
| `SCALE-04` | Load Balancing | medium | Load balancer with `/health` & `/ready` probes + TLS |
| `SCALE-05` | Circuit Breakers | high | Closed/Open/Half-Open isolation with fallbacks |
| `SCALE-06` | Idempotency Keys | critical | Atomic `Idempotency-Key` deduplication on payments/orders |

## 5. Make It Reliable (`/solidify.reliable`)

| ID | Check | Severity | Target |
| :--- | :--- | :---: | :--- |
| `REL-01` | Automatic Backups | critical | Daily automated off-instance backups + tested restore drill |
| `REL-02` | Structured Logs | high | JSON logs with correlation IDs & PII/secret redaction |
| `REL-03` | Trace Requests | medium | OpenTelemetry tracing across app, auth, APIs & DB |
| `REL-04` | API Timeouts | high | Explicit finite connect/read timeouts + retry UX |
| `REL-05` | Integration Tests | high | CI integration tests covering critical user journeys |
| `REL-06` | Auto Rollbacks | high | Automated rollback on failed health/smoke checks |
| `REL-07` | Watch p95 Latency | medium | p95/p99 latency histograms & 5xx SLO alerting |

## 6. Make It Polished — Optional (`/solidify.polish`)

| ID | Check | Severity | Target |
| :--- | :--- | :---: | :--- |
| `POLISH-01` | Visual Hierarchy | low | One clear focal headline and one primary button |
| `POLISH-02` | 12-Column Grid | low | Shared responsive grid, container, and gutters |
| `POLISH-03` | Type Scale | low | Disciplined 3–5 step typographic scale via tokens |
| `POLISH-04` | One Accent Color | low | Quiet neutrals with one primary accent color |
| `POLISH-05` | Depth / Hero Visual | low | Optional lazy-loaded glass/3D/WebGL hero with static fallback |
| `POLISH-06` | Staggered Reveal | low | Fast entrance animation (`< 600ms`) honoring reduced motion |
| `POLISH-07` | Scroll-Linked Motion | low | Compositor-only scroll choreography maintaining contrast |
| `POLISH-08` | Micro-Interactions | low | Crisp hover, `:focus-visible`, active & loading feedback |
