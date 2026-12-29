---
description: "Audit and harden performance: caching, debounce, lazy images, WebP, pagination, N+1 queries, and Brotli."
---

# /solidify.fast

Run the **Make It Fast** pillar (`FAST-01`–`FAST-07`) to eliminate slow requests, bloated payloads, and unnecessary database trips.

## Arguments & Scope
- Optional arguments: target path/module to focus on, specific check IDs (e.g., `FAST-05 FAST-06`), or `audit-only` (report findings with `file:line` without editing code).
- Read `.solidify/memory/standards.md` first for latency/LCP targets and any documented `N/A` or waived checks.

## Discovery & Baseline
1. Run `solidify audit . --pillar fast` (if the CLI is available) as an initial signal — treat manual/heuristic items carefully.
2. Inspect API/list endpoints, ORM/SQL repositories & schema indexes, cache/Redis configuration, search/autocomplete UI components, image markup & static assets, and server/CDN/proxy compression settings.

## Checks to Audit & Harden
1. **FAST-01 — Redis Caching:**
   - Add cache-aside Redis (or configured distributed cache) for hot, expensive read paths with explicit TTLs and write-through/delete invalidation on mutations.
   - Scope cache keys cleanly (e.g., include tenant/user/locale/query params) to avoid cross-user data leaks; avoid caching sensitive PII unless explicitly encrypted/scoped.
   - Degrade gracefully to DB reads (with logging) when cache is unreachable; guard hot keys against stampede where traffic warrants.
2. **FAST-02 — Debounce Search:**
   - Debounce search/autocomplete/filter inputs (`250–400ms`), enforce a sensible minimum query length, and cancel stale in-flight requests (`AbortController` or request-sequence guard) so out-of-order responses never overwrite newer results.
   - Clear pending timers on unmount and preserve immediate responsiveness for explicit Enter/Submit actions.
3. **FAST-03 — Lazy-Load Images:**
   - Add `loading="lazy"` and `decoding="async"` to below-the-fold images.
   - Keep above-the-fold hero/LCP images **eager** with `fetchpriority="high"` (or framework priority prop) so LCP never regresses.
4. **FAST-04 — Images to WebP:**
   - Convert large raster PNG/JPEG photos (especially `> 250 KB`) to WebP/AVIF with responsive `srcset`/`sizes` variants and explicit `width`/`height` attributes.
   - Preserve vector SVGs for logos/icons/diagrams — do not blindly rasterize crisp vector graphics.
5. **FAST-05 — Paginate Results:**
   - Enforce an explicit default page size (`20–50`) and hard max limit (`<= 100`) on every API list endpoint; reject or clamp excessive limits.
   - Use stable deterministic ordering (include unique tie-breaker like `id`) for offset/cursor pagination and return pagination metadata (`next_cursor` or `page`/`limit`/`total`). Consider omitting expensive exact `COUNT(*)` on huge tables.
6. **FAST-06 — Fix N+1 Queries:**
   - Inspect list handlers, serializers, GraphQL resolvers, and loops for per-row DB or API calls; replace with eager loading (`selectinload`/`joinedload`/`include`), SQL joins, or batching (`DataLoader`).
   - Verify database indexes exist for common foreign keys, filter columns, and sort keys (especially composite indexes matching `WHERE` + `ORDER BY`).
7. **FAST-07 — Brotli Compression:**
   - Enable Brotli (`br`) with gzip fallback for HTML, CSS, JS, SVG, and JSON responses (`>= 1 KB`) at the edge proxy, CDN, or server middleware, and emit `Vary: Accept-Encoding`.
   - Do not double-compress already-compressed binaries (images, video, woff2, zip). Avoid compressing sensitive secrets reflected alongside attacker-controlled input (BREACH consideration).

## Verification & Output
- Unless running in `audit-only` mode, make minimal, idiomatic changes and avoid altering unrelated behavior.
- Add or update tests/assertions proving query counts stay constant, pagination bounds are enforced, cache hits/invalidations/fallback work, debounce/cancellation behaves properly, or compression headers are returned.
- Run relevant tests, linter, and build; if a check is `N/A` (e.g., no frontend images in a pure API), explain why instead of marking it verified.
- Update only fully verified checks in `.solidify/checklists/production-readiness.md`, keeping the exact `- [x] **FAST-XX**` syntax.
- Summarize changes, before/after metrics (if measured), and any manual/infra follow-ups (e.g., CDN Brotli toggle, Redis provisioning).
