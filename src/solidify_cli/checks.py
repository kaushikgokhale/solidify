"""Declarative catalog of Solidify's 6 production-readiness pillars and all checks."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Severity = Literal["critical", "high", "medium", "low"]


@dataclass(frozen=True)
class Pillar:
    key: str
    slug: str
    title: str
    tagline: str
    command: str
    description: str
    optional: bool = False


@dataclass(frozen=True)
class CheckDefinition:
    id: str
    pillar: str
    title: str
    prompt: str
    why: str
    severity: Severity
    target: str
    acceptance: str


PILLARS: tuple[Pillar, ...] = (
    Pillar(
        key="fast",
        slug="FAST",
        title="Make It Fast",
        tagline="Performance & response efficiency",
        command="/solidify.fast",
        description="Eliminate slow queries, redundant network requests, heavy assets, and uncompressed payloads.",
    ),
    Pillar(
        key="ux",
        slug="UX",
        title="Make It Look Good",
        tagline="Perceived speed & resilient UX states",
        command="/solidify.ux",
        description="Keep the UI responsive, predictable, and calm across loading, empty, error, and mobile states.",
    ),
    Pillar(
        key="secure",
        slug="SEC",
        title="Make It Secure",
        tagline="Authentication, secrets, authorization & input safety",
        command="/solidify.secure",
        description="Harden passwords, secrets, cookies, access control, queries, and abuse protection before launch.",
    ),
    Pillar(
        key="scale",
        slug="SCALE",
        title="Make It Scalable",
        tagline="Throughput, isolation & fault tolerance",
        command="/solidify.scale",
        description="Decouple heavy work, keep servers stateless, distribute load, and prevent cascading or duplicate failures.",
    ),
    Pillar(
        key="reliable",
        slug="REL",
        title="Make It Reliable",
        tagline="Backups, observability, testing & safe deploys",
        command="/solidify.reliable",
        description="Ensure data survives failures, slow paths are traceable, bad releases auto-rollback, and user flows stay verified.",
    ),
    Pillar(
        key="polish",
        slug="POLISH",
        title="Make It Polished",
        tagline="Visual craft, hierarchy, grid & purposeful motion",
        command="/solidify.polish",
        description="Elevate UI beyond generic templates with clear hierarchy, disciplined typography, restraint, and responsive motion.",
        optional=True,
    ),
)

PILLAR_MAP: dict[str, Pillar] = {p.key: p for p in PILLARS}

CHECKS: tuple[CheckDefinition, ...] = (
    # --- Pillar 1: FAST (7 checks) ---
    CheckDefinition(
        id="FAST-01",
        pillar="fast",
        title="Redis Caching",
        prompt="Add Redis caching to hot read paths so responses return in milliseconds.",
        why="Repeated expensive DB or API reads add latency and overload the database.",
        severity="high",
        target="Hot read p95 <= 50ms with cache-aside TTL and invalidation.",
        acceptance="Frequently read endpoints check cache first, define explicit TTLs, invalidate on writes, and degrade gracefully if Redis is unavailable.",
    ),
    CheckDefinition(
        id="FAST-02",
        pillar="fast",
        title="Debounce Search",
        prompt="Debounce search inputs so every keystroke does not fire a network request.",
        why="Per-keystroke requests waste bandwidth, spike backend load, and cause out-of-order UI flashes.",
        severity="medium",
        target="250-400ms debounce + AbortController for in-flight cancellation.",
        acceptance="Search/autocomplete inputs debounce input, cancel stale requests, and handle minimum query length cleanly.",
    ),
    CheckDefinition(
        id="FAST-03",
        pillar="fast",
        title="Lazy-Load Images",
        prompt="Lazy-load below-the-fold images so pages open immediately.",
        why="Eagerly downloading off-screen media delays LCP and wastes mobile data.",
        severity="medium",
        target="Above-the-fold hero prioritized; below-the-fold uses loading='lazy'.",
        acceptance="Non-critical images use native lazy loading (or IntersectionObserver), and hero media keeps eager/high fetch priority.",
    ),
    CheckDefinition(
        id="FAST-04",
        pillar="fast",
        title="Images to WebP",
        prompt="Convert heavy raster photos to WebP (or AVIF) with proper sizing.",
        why="Uncompressed PNG/JPEG assets bloat page weight and slow mobile loads.",
        severity="medium",
        target="Modern WebP/AVIF delivery with srcset/width-height attributes.",
        acceptance="Static/uploaded images are served in WebP/AVIF with responsive variants and explicit dimensions.",
    ),
    CheckDefinition(
        id="FAST-05",
        pillar="fast",
        title="Paginate Results",
        prompt="Paginate API list endpoints so collections never return unbounded payloads.",
        why="Unbounded SELECT/find calls degrade rapidly as tables grow and can OOM servers or clients.",
        severity="high",
        target="Explicit page size default (e.g. 20-50) and hard max cap (<= 100).",
        acceptance="Every list endpoint enforces limit/offset or cursor pagination, returns pagination metadata, and rejects unbounded limits.",
    ),
    CheckDefinition(
        id="FAST-06",
        pillar="fast",
        title="Fix N+1 Queries",
        prompt="Eliminate N+1 database queries using eager loading, joins, or batching.",
        why="Issuing a query inside a loop turns one logical request into dozens or hundreds of DB round-trips.",
        severity="high",
        target="Constant query count per list endpoint regardless of item count.",
        acceptance="No ORM/SQL queries execute inside loops for list serialization; queries use joins/includes/DataLoader batching and indexes exist on join/filter keys.",
    ),
    CheckDefinition(
        id="FAST-07",
        pillar="fast",
        title="Brotli Compression",
        prompt="Enable Brotli (with gzip fallback) HTTP compression for text assets and JSON.",
        why="Uncompressed JS, CSS, HTML, and JSON payloads inflate transfer times over mobile networks.",
        severity="medium",
        target="Brotli (`br`) negotiated at edge/server with gzip fallback for >= 1KB text.",
        acceptance="Reverse proxy, CDN, or server middleware compresses HTML/CSS/JS/SVG/JSON using Brotli with Vary: Accept-Encoding.",
    ),
    # --- Pillar 2: UX / LOOK GOOD (6 checks) ---
    CheckDefinition(
        id="UX-01",
        pillar="ux",
        title="Skeleton Loaders",
        prompt="Add skeleton loaders matching final layout geometry so users never see a blank screen.",
        why="Blank flashes and bare spinners make apps feel broken and slower than they are.",
        severity="medium",
        target="Skeleton placeholders for every async view taking > 150ms.",
        acceptance="Primary feeds, tables, cards, and detail pages show layout-matched skeleton loaders with accessible loading states.",
    ),
    CheckDefinition(
        id="UX-02",
        pillar="ux",
        title="Optimistic UI",
        prompt="Add optimistic UI updates with rollback for low-risk frequent mutations.",
        why="Waiting on network round-trips for likes, toggles, or reorders makes interactions feel sluggish.",
        severity="low",
        target="Immediate UI feedback on reversible actions with error rollback.",
        acceptance="Low-risk actions update UI immediately, reconcile with server response, and cleanly roll back with a clear toast/message on failure.",
    ),
    CheckDefinition(
        id="UX-03",
        pillar="ux",
        title="Stop Layout Shifts",
        prompt="Reserve space for images, ads, embeds, and dynamic banners to eliminate CLS.",
        why="Unexpected layout jumps cause mis-clicks (e.g. hitting Pay or Cancel accidentally).",
        severity="high",
        target="Cumulative Layout Shift (CLS) < 0.1.",
        acceptance="Images, videos, iframes, ads, and async widgets reserve aspect-ratio or fixed min-height containers; web fonts avoid jarring reflow.",
    ),
    CheckDefinition(
        id="UX-04",
        pillar="ux",
        title="Responsive Layouts",
        prompt="Make layouts genuinely responsive across mobile, tablet, and desktop breakpoints.",
        why="Fixed widths and desktop-only tables break navigation and usability on phones.",
        severity="high",
        target="Zero horizontal overflow from 360px to 1440px+ viewports.",
        acceptance="Core user flows work cleanly on mobile (360px-430px), tablet, and desktop with usable touch targets (>= 44px) and fluid grids.",
    ),
    CheckDefinition(
        id="UX-05",
        pillar="ux",
        title="Empty States",
        prompt="Design purposeful empty states with a clear message and primary action.",
        why="Blank lists confuse new users and fail to guide them toward their first meaningful action.",
        severity="medium",
        target="Every list, search, filter, and dashboard handles zero-result states.",
        acceptance="Zero-data and no-search-match screens display helpful copy, optional illustration/icon, and a clear next-step CTA.",
    ),
    CheckDefinition(
        id="UX-06",
        pillar="ux",
        title="Page Transitions",
        prompt="Add smooth, GPU-friendly page and state transitions respecting reduced-motion preferences.",
        why="Abrupt snaps feel harsh; overly heavy animations feel slow or trigger motion sickness.",
        severity="low",
        target="150-300ms transform/opacity transitions with prefers-reduced-motion support.",
        acceptance="Route and modal transitions animate compositor properties only and disable or simplify automatically when prefers-reduced-motion: reduce is set.",
    ),
    # --- Pillar 3: SECURE (6 checks) ---
    CheckDefinition(
        id="SEC-01",
        pillar="secure",
        title="Argon2id Hashing",
        prompt="Hash passwords with Argon2id (never plaintext, MD5, SHA-1, or fast SHA-256).",
        why="Weak or unsalted hashes allow rapid offline cracking if the database leaks.",
        severity="critical",
        target="Argon2id (e.g. m=65536 KiB, t>=2, p>=1) with per-password salt.",
        acceptance="Password creation/login uses Argon2id (or documented compliant migration path from bcrypt/scrypt) and constant-time comparison.",
    ),
    CheckDefinition(
        id="SEC-02",
        pillar="secure",
        title="Hide API Keys",
        prompt="Keep all private API keys and secrets strictly on the server and out of source control.",
        why="Client-bundled or committed keys are trivially extracted and abused.",
        severity="critical",
        target="Zero secrets in frontend bundles, git history, or public env prefixes.",
        acceptance="Private keys load from server-side environment/secret manager only, `.env` is gitignored, `.env.example` holds placeholders, and secret scanning passes.",
    ),
    CheckDefinition(
        id="SEC-03",
        pillar="secure",
        title="Add RBAC (Roles)",
        prompt="Enforce role-based access control (and ownership checks) on every protected endpoint.",
        why="Relying on hidden UI buttons or auth-only checks exposes admin and other users' data.",
        severity="critical",
        target="Deny-by-default authorization with least-privilege roles (e.g. admin/editor/viewer).",
        acceptance="Server-side middleware/guards verify both authentication and role/ownership on every mutating or sensitive route; tests cover unauthorized/forbidden cases.",
    ),
    CheckDefinition(
        id="SEC-04",
        pillar="secure",
        title="Stop SQL Injection",
        prompt="Use parameterized queries or safe ORM builders everywhere; ban raw SQL interpolation.",
        why="Interpolating user input into SQL lets attackers read, modify, or destroy the entire database.",
        severity="critical",
        target="Zero dynamic SQL string concatenation/f-strings/template literals with user input.",
        acceptance="All DB queries use bind parameters or safe ORM APIs; dynamic sort/filter identifiers are validated against strict allowlists.",
    ),
    CheckDefinition(
        id="SEC-05",
        pillar="secure",
        title="Rate Limiting",
        prompt="Add rate limiting on auth, public API, and expensive endpoints returning HTTP 429.",
        why="Unthrottled endpoints invite credential stuffing, bot scraping, spam, and bill shock.",
        severity="high",
        target="Strict limits on auth (e.g. 5-10/min) and tiered API limits with Retry-After.",
        acceptance="Rate limiter backs auth/write/AI/search routes (distributed store for multi-instance deployments) and returns 429 with clear headers.",
    ),
    CheckDefinition(
        id="SEC-06",
        pillar="secure",
        title="Secure Cookies",
        prompt="Configure session/auth cookies with HttpOnly, Secure, and SameSite attributes.",
        why="Unprotected cookies expose user sessions to XSS theft, MITM downgrade, and CSRF.",
        severity="critical",
        target="HttpOnly + Secure + SameSite=Lax/Strict (+ explicit expiry/rotation).",
        acceptance="All auth/session cookies set HttpOnly, Secure (in prod), SameSite=Lax or Strict, and CSRF protection exists where cookie auth is used.",
    ),
    # --- Pillar 4: SCALABLE (6 checks) ---
    CheckDefinition(
        id="SCALE-01",
        pillar="scale",
        title="Horizontal Scaling",
        prompt="Ensure the application can run cleanly across multiple instances/replicas.",
        why="Single-instance assumptions break once traffic or availability requires more than one node.",
        severity="high",
        target="Container/process config supports N >= 2 replicas with clean SIGTERM shutdown.",
        acceptance="App boots identically across replicas, runs migrations safely outside per-instance startup races, and handles graceful shutdown with readiness/liveness probes.",
    ),
    CheckDefinition(
        id="SCALE-02",
        pillar="scale",
        title="Background Queues",
        prompt="Move heavy or slow work (video, email, exports, AI jobs) to a background job queue.",
        why="Blocking HTTP requests on slow work ties up workers, hits timeouts, and frustrates users.",
        severity="high",
        target="Async queue with retries, exponential backoff, dead-letter handling, and status polling.",
        acceptance="Long-running tasks return 202 Accepted (or job ID) immediately, process via a durable worker queue, and expose failure visibility.",
    ),
    CheckDefinition(
        id="SCALE-03",
        pillar="scale",
        title="Stateless Servers",
        prompt="Remove in-memory sessions, local disk uploads, and node-local mutable state.",
        why="Local memory/disk breaks as soon as requests land on different servers or containers restart.",
        severity="high",
        target="Shared external store (Redis/DB/object storage) for sessions, carts, cache, and files.",
        acceptance="No session state, cart state, locks, or user uploads are stored exclusively in process memory or ephemeral local filesystem.",
    ),
    CheckDefinition(
        id="SCALE-04",
        pillar="scale",
        title="Load Balancing",
        prompt="Configure health-checked load balancing across application instances.",
        why="Without even traffic distribution and health checks, traffic overloads one node or hits dead instances.",
        severity="medium",
        target="L7/L4 load balancer with `/health` / `/ready` probes and TLS termination.",
        acceptance="Deployment/infra config defines load balancing, health check paths, draining, and proper forwarded-header handling (`X-Forwarded-For`, `X-Forwarded-Proto`).",
    ),
    CheckDefinition(
        id="SCALE-05",
        pillar="scale",
        title="Circuit Breakers",
        prompt="Wrap flaky external dependencies in circuit breakers and bounded fallbacks.",
        why="When one downstream service stalls, unchecked retries cascade and take down the entire app.",
        severity="high",
        target="Closed/Open/Half-Open state handling with explicit failure threshold and fallback.",
        acceptance="Critical third-party calls fail fast when open, log state transitions, recover automatically via half-open probes, and isolate failures.",
    ),
    CheckDefinition(
        id="SCALE-06",
        pillar="scale",
        title="Idempotency Keys",
        prompt="Enforce idempotency keys on payments, orders, and non-idempotent POST mutations.",
        why="Network retries and double-taps otherwise charge customers twice or create duplicate records.",
        severity="critical",
        target="Unique idempotency key persisted atomically with cached response replay.",
        acceptance="Payment/checkout/order-creation endpoints accept and deduplicate `Idempotency-Key` (backed by unique DB constraint or atomic cache) and return the original result on retry.",
    ),
    # --- Pillar 5: RELIABLE (7 checks) ---
    CheckDefinition(
        id="REL-01",
        pillar="reliable",
        title="Automatic Backups",
        prompt="Configure automated scheduled backups with retention and tested restore steps.",
        why="One bad migration, accidental delete, or disk loss permanently destroys user data without backups.",
        severity="critical",
        target="Daily automated encrypted backups, retention policy, and verified restore drill.",
        acceptance="Database/storage backup schedule is codified or documented, stored off-instance, retains multiple recovery points, and includes a tested restore runbook.",
    ),
    CheckDefinition(
        id="REL-02",
        pillar="reliable",
        title="Structured Logs",
        prompt="Replace ad-hoc print/console logs with structured JSON logging and request correlation IDs.",
        why="Unstructured text logs are painful to search, correlate, or alert on during an outage.",
        severity="high",
        target="JSON logs with timestamp, level, service, request_id, event, and zero leaked secrets.",
        acceptance="App uses a structured logger with consistent fields, redacts PII/tokens/passwords, and tags every request with a correlation ID.",
    ),
    CheckDefinition(
        id="REL-03",
        pillar="reliable",
        title="Trace Requests",
        prompt="Add OpenTelemetry distributed tracing across app, auth, external APIs, and database.",
        why="Without traces, diagnosing why a request took 950ms across services is guesswork.",
        severity="medium",
        target="OTel trace context propagated across HTTP, jobs, and DB spans.",
        acceptance="OpenTelemetry (or compatible exporter) instruments HTTP handlers, DB queries, and outbound requests with configurable sampling and exporter endpoint.",
    ),
    CheckDefinition(
        id="REL-04",
        pillar="reliable",
        title="API Timeouts",
        prompt="Set explicit connect/read timeouts on every outbound HTTP, DB, and SDK request.",
        why="Default infinite timeouts let hung downstream calls exhaust worker threads and freeze the app.",
        severity="high",
        target="Explicit finite timeout (e.g. 3-10s for HTTP APIs) plus user-friendly retry UX.",
        acceptance="Every outbound HTTP client, SDK call, and DB pool defines explicit timeouts and surfaces clear timeout errors with safe retry options.",
    ),
    CheckDefinition(
        id="REL-05",
        pillar="reliable",
        title="Integration Tests",
        prompt="Add end-to-end integration tests covering critical user journeys (login, core flow, payment).",
        why="Unit tests with mocks miss broken wiring between routes, auth, DB schema, and payment webhooks.",
        severity="high",
        target="Automated CI tests covering happy path + failure path of top critical flows.",
        acceptance="Integration test suite exercises real routing/DB/auth flows in CI and blocks merges on failure.",
    ),
    CheckDefinition(
        id="REL-06",
        pillar="reliable",
        title="Auto Rollbacks",
        prompt="Implement automated rollback triggers and backward-compatible migrations for deploys.",
        why="When a bad release ships, manual scrambling extends downtime and harms users.",
        severity="high",
        target="Health/error-rate gate triggers rollback within minutes; expand-contract migrations.",
        acceptance="CI/CD pipeline supports instant or automated rollback on failed health checks/smoke tests, and DB migrations are reversible or backward-compatible.",
    ),
    CheckDefinition(
        id="REL-07",
        pillar="reliable",
        title="Watch p95 Latency",
        prompt="Track and alert on p95/p99 API latency (not just averages) plus error rate.",
        why="Averages hide the slowest 5% of users experiencing multi-second hangs.",
        severity="medium",
        target="p95 latency & 5xx error-rate dashboards and alert thresholds defined.",
        acceptance="Metrics instrumentation records request duration histograms per route, calculates p95/p99, and documents SLO thresholds and alert routing.",
    ),
    # --- Pillar 6: DESIGN POLISH (8 checks, optional) ---
    CheckDefinition(
        id="POLISH-01",
        pillar="polish",
        title="Visual Hierarchy",
        prompt="Make the primary message and action unmistakable: one big line, one primary button.",
        why="Competing headlines and multiple primary CTAs dilute focus and lower conversion.",
        severity="low",
        target="One clear H1 focal point and one dominant primary CTA above the fold.",
        acceptance="Hero and key views present a clear reading order, restrained supporting copy, and unambiguous primary vs secondary actions.",
    ),
    CheckDefinition(
        id="POLISH-02",
        pillar="polish",
        title="12-Column Grid",
        prompt="Align layout sections to a consistent responsive grid (e.g. 12-column desktop).",
        why="Ad-hoc pixel offsets create sloppy alignment and inconsistent rhythm across pages.",
        severity="low",
        target="Shared container max-width, gutters, and grid rules across views.",
        acceptance="Sections, cards, headers, and forms align to shared grid tokens without arbitrary one-off spacing.",
    ),
    CheckDefinition(
        id="POLISH-03",
        pillar="polish",
        title="Type Scale",
        prompt="Consolidate font sizes into a disciplined scale (e.g. display / body / UI label).",
        why="Using 8-10 arbitrary font sizes creates visual noise and hurts readability.",
        severity="low",
        target="Cohesive type scale (3-5 core sizes) with consistent line-height and weights.",
        acceptance="CSS/design tokens define a small, intentional type scale and components reference tokens rather than arbitrary px values.",
    ),
    CheckDefinition(
        id="POLISH-04",
        pillar="polish",
        title="One Accent Color",
        prompt="Use a calm neutral palette with one disciplined accent color for key actions.",
        why="Too many bright accents compete for attention and weaken brand clarity.",
        severity="low",
        target="Neutral surface/text tokens + 1 primary accent (plus semantic error/success/warning).",
        acceptance="Design tokens keep chrome quiet and reserve the brand accent for primary CTAs, active indicators, and focus rings.",
    ),
    CheckDefinition(
        id="POLISH-05",
        pillar="polish",
        title="Depth / Hero Visual",
        prompt="Add purposeful visual depth (glass/3D/WebGL hero) with a fast static fallback.",
        why="Heavy 3D/WebGL scenes without fallbacks hurt load time, battery life, and accessibility.",
        severity="low",
        target="Optional hero visual progressive enhancement with non-WebGL/mobile fallback.",
        acceptance="If used, WebGL/3D/canvas visuals lazy-load, stay within frame/bundle budgets, pause off-screen, and degrade gracefully.",
    ),
    CheckDefinition(
        id="POLISH-06",
        pillar="polish",
        title="Staggered Reveal",
        prompt="Use subtle staggered text/element entrance animations for key hero moments.",
        why="Gentle choreography directs attention cleanly without delaying readability.",
        severity="low",
        target="Short entrance reveal (< 600ms total) with prefers-reduced-motion bypass.",
        acceptance="Key headlines remain readable immediately on SSR/fallback, avoid blocking interaction, and skip animation under reduced motion.",
    ),
    CheckDefinition(
        id="POLISH-07",
        pillar="polish",
        title="Scroll-Linked Motion",
        prompt="Use restrained scroll-linked transitions (e.g. floating nav, theme/section shifts).",
        why="Tasteful scroll choreography guides storytelling while maintaining contrast and comfort.",
        severity="low",
        target="Smooth compositor-only scroll transforms with maintained WCAG contrast.",
        acceptance="Scroll effects use performant APIs (`transform`/`opacity`/Scroll-driven CSS), never hijack scrolling, and preserve contrast across themes.",
    ),
    CheckDefinition(
        id="POLISH-08",
        pillar="polish",
        title="Micro-Interactions",
        prompt="Add crisp hover, focus-visible, active, and feedback states on interactive controls.",
        why="Controls that respond immediately feel trustworthy, tactile, and accessible.",
        severity="low",
        target="Visible hover, focus-visible, active, disabled, and loading states on all controls.",
        acceptance="Buttons, links, inputs, and cards provide consistent tactile feedback, clear keyboard focus rings, and instant disabled/loading states.",
    ),
)

CHECK_MAP: dict[str, CheckDefinition] = {c.id: c for c in CHECKS}


def get_checks(pillar: str | None = None, *, include_polish: bool = True) -> list[CheckDefinition]:
    """Return checks filtered by pillar key and optional polish inclusion."""
    result: list[CheckDefinition] = []
    for check in CHECKS:
        if pillar and check.pillar != pillar:
            continue
        if not pillar and not include_polish and check.pillar == "polish":
            continue
        result.append(check)
    return result


def get_pillar_counts() -> dict[str, int]:
    """Return count of checks per pillar key."""
    counts = {p.key: 0 for p in PILLARS}
    for check in CHECKS:
        counts[check.pillar] += 1
    return counts
