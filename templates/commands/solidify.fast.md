---
description: "Audit and harden performance: caching, debounce, lazy images, WebP, pagination, N+1 queries, and Brotli."
---

# /solidify.fast

Run the **Make It Fast** pillar (`FAST-01`–`FAST-07`) to eliminate slow requests, bloated payloads, and unnecessary DB trips.

## Checks to Audit & Harden
1. **FAST-01 — Redis Caching:** Add cache-aside Redis (or configured distributed cache) for hot read paths with explicit TTLs, write invalidation, and graceful fallback when cache is unreachable.
2. **FAST-02 — Debounce Search:** Debounce search/autocomplete inputs (`250–400ms`), enforce sensible min query length, and cancel stale in-flight requests (`AbortController`).
3. **FAST-03 — Lazy-Load Images:** Add `loading="lazy"` (and `decoding="async"`) to below-the-fold images while keeping hero/LCP images eager with high fetch priority.
4. **FAST-04 — Images to WebP:** Convert large PNG/JPEG photos to WebP/AVIF, generate responsive variants where helpful, and set explicit `width`/`height`.
5. **FAST-05 — Paginate Results:** Enforce default page size (`20–50`) and hard max limit (`<= 100`) on all API list endpoints with cursor or offset metadata.
6. **FAST-06 — Fix N+1 Queries:** Inspect list serializers, resolvers, and loops for per-row queries; replace with eager loading, SQL joins, or batching (`DataLoader`). Verify indexes exist on filter/join keys.
7. **FAST-07 — Brotli Compression:** Enable Brotli (`br`) with gzip fallback for HTML, CSS, JS, SVG, and JSON responses (`>= 1KB`) at server or edge proxy level.

## Output
- Implement approved fixes cleanly without changing unrelated behavior.
- Add or update tests/benchmarks verifying query count, pagination bounds, debounce, or compression headers.
- Update verified items in `.solidify/checklists/production-readiness.md`.
