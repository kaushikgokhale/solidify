"""Fast local heuristic static auditor across Solidify's 6 production pillars."""

from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal

from solidify_cli.checks import CHECK_MAP, PILLARS, Severity

Status = Literal["pass", "warn", "fail", "manual"]

IGNORED_DIRS = {
    ".git",
    ".solidify",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".cache",
    "coverage",
    "target",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
}

CODE_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".mjs",
    ".cjs",
    ".go",
    ".rs",
    ".rb",
    ".php",
    ".java",
    ".kt",
    ".cs",
    ".vue",
    ".svelte",
    ".html",
    ".htm",
    ".css",
    ".scss",
}

CONFIG_EXTENSIONS = {
    ".yml",
    ".yaml",
    ".json",
    ".toml",
    ".ini",
    ".env",
    ".conf",
    ".cfg",
    ".tf",
    ".hcl",
}

FRONTEND_EXTENSIONS = {".jsx", ".tsx", ".vue", ".svelte", ".html", ".htm"}
STYLE_EXTENSIONS = {".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
IMG_EXTENSIONS = {".png", ".jpg", ".jpeg"}

MAX_FILE_BYTES = 512 * 1024

SECRET_PATTERNS = [
    ("OpenAI key", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("Stripe live secret", re.compile(r"\bsk_live_[A-Za-z0-9]{16,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

SQL_INTERP_PATTERNS = [
    re.compile(r"""(?:execute|query|raw)\s*\(\s*f["']\s*(?:SELECT|INSERT|UPDATE|DELETE)\b""", re.I),
    re.compile(r"""(?:execute|query|raw)\s*\(\s*`[^`]*\$\{[^}]+\}[^`]*(?:SELECT|INSERT|UPDATE|DELETE)""", re.I),
    re.compile(r"""(?:SELECT|INSERT|UPDATE|DELETE)\s+.+\+\s*(?:req\.|request\.|params\.|query\.|body\.)""", re.I),
]

WEAK_HASH_PATTERN = re.compile(
    r"""(?:hashlib\.(?:md5|sha1)\s*\(|createHash\(\s*['"](?:md5|sha1)['"]\s*\))""",
    re.I,
)

CLIENT_SECRET_ENV_PATTERN = re.compile(
    r"""\b(?:NEXT_PUBLIC_|VITE_|REACT_APP_)[A-Z0-9_]*(?:SECRET|PRIVATE_KEY|SERVICE_ROLE|PASSWORD|API_KEY)\b"""
)

ARGON2_PATTERN = re.compile(r"\bargon2(?:id)?\b", re.I)
REDIS_PATTERN = re.compile(r"\b(?:redis|ioredis|upstash|@upstash/redis)\b", re.I)
DEBOUNCE_PATTERN = re.compile(r"\b(?:debounce|useDebounce|useDebouncedValue|debounced)\b", re.I)
BROTLI_PATTERN = re.compile(r"\b(?:brotli|compression|shrink-ray|compress)\b", re.I)
PAGINATION_PATTERN = re.compile(r"\b(?:limit|offset|cursor|per_page|pageSize|page_size|paginate)\b", re.I)
RATE_LIMIT_PATTERN = re.compile(r"\b(?:rateLimit|rate_limit|slowapi|ratelimit|throttl|express-rate-limit|429)\b", re.I)
QUEUE_PATTERN = re.compile(r"\b(?:celery|bullmq|bull|rq|dramatiq|sidekiq|sqs|rabbitmq|kafka|inngest|trigger\.dev|qstash|job[_-]?queue)\b", re.I)
CIRCUIT_PATTERN = re.compile(r"\b(?:circuit[_-]?breaker|opossum|pybreaker|resilience4j|tenacity|cockatiel|half[_-]?open)\b", re.I)
IDEMPOTENCY_PATTERN = re.compile(r"\b(?:idempotency[_-]?key|Idempotency-Key|idempotent)\b", re.I)
STRUCTURED_LOG_PATTERN = re.compile(r"\b(?:structlog|pino|winston|bunyan|zerolog|loguru|jsonlogger|JSONFormatter)\b", re.I)
OTEL_PATTERN = re.compile(r"\b(?:opentelemetry|@opentelemetry|otel|trace_id|span_id|sentry)\b", re.I)
TIMEOUT_PATTERN = re.compile(
    r"(?:\btimeout\s*[=:]|AbortSignal\.timeout|\bsignal\s*:|\bConnectTimeout\b|\bReadTimeout\b)",
    re.I,
)
BACKUP_PATTERN = re.compile(r"\b(?:pg_dump|mysqldump|mongodump|velero|backup|point[_-]?in[_-]?time|pitr|wal-g)\b", re.I)
ROLLBACK_PATTERN = re.compile(r"\b(?:rollback|blue[_-]?green|canary|revert|deployment_status)\b", re.I)
P95_PATTERN = re.compile(r"\b(?:p95|p99|histogram|prometheus|statsd|datadog|grafana|percentile)\b", re.I)
SKELETON_PATTERN = re.compile(r"\b(?:skeleton|shimmer|animate-pulse|SkeletonLoader|loading\.tsx)\b", re.I)
OPTIMISTIC_PATTERN = re.compile(r"\b(?:useOptimistic|optimisticUpdate|optimistic)\b", re.I)
EMPTY_STATE_PATTERN = re.compile(r"\b(?:empty[_-]?state|EmptyState|no results|no items|nothing yet)\b", re.I)
REDUCED_MOTION_PATTERN = re.compile(r"prefers-reduced-motion", re.I)
COOKIE_SET_PATTERN = re.compile(r"\b(?:set_cookie|res\.cookie|Set-Cookie|cookies\(\)\.set)\b", re.I)
COOKIE_SAFE_FLAGS = re.compile(r"\b(?:httponly|httpOnly)\b")
HEALTH_PATTERN = re.compile(r"""['"](?:/health|/healthz|/ready|/readyz|/livez)['"]""")
RBAC_PATTERN = re.compile(r"\b(?:rbac|role|permissions?|require_role|hasRole|authorize|@roles|is_admin)\b", re.I)
IMG_TAG_PATTERN = re.compile(r"<img\b[^>]*>", re.I)
ABOVE_FOLD_IMG_HINT = re.compile(r"\b(?:logo|brand-logo|wordmark|favicon|hero)\b", re.I)
STATIC_BUNDLERS = {"vite", "astro", "react-scripts", "parcel", "@vitejs/plugin-react"}
SERVER_FRAMEWORKS = {
    "express",
    "fastify",
    "hono",
    "koa",
    "next",
    "nuxt",
    "@sveltejs/kit",
    "@remix-run/node",
    "nestjs",
    "@nestjs/core",
    "prisma",
    "@prisma/client",
    "drizzle-orm",
    "mongoose",
    "sequelize",
    "pg",
    "mysql2",
    "ioredis",
    "redis",
    "firebase-admin",
    "typeorm",
}
BACKEND_EXTENSIONS = {".py", ".go", ".rs", ".rb", ".php", ".java", ".kt", ".cs"}
SEARCH_INPUT_PATTERN = re.compile(r"""(?:type\s*=\s*["']search["']|placeholder\s*=\s*["'][^"']*search)""", re.I)
FETCH_CALL_PATTERN = re.compile(r"\b(?:fetch|axios\.(?:get|post|put|delete)|requests\.(?:get|post|put|delete)|httpx\.(?:get|post|put|delete))\s*\(")
PRINT_LOG_PATTERN = re.compile(r"\b(?:console\.log|print)\s*\(")
FONT_SIZE_PATTERN = re.compile(r"font-size\s*:\s*([0-9.]+(?:px|rem|em))", re.I)
HEX_COLOR_PATTERN = re.compile(r"#[0-9a-fA-F]{6}\b")
FOCUS_VISIBLE_PATTERN = re.compile(r":focus-visible|\bfocus-visible:")
GRID_PATTERN = re.compile(r"\b(?:grid-cols-12|repeat\(\s*12|12-col|display\s*:\s*grid)\b", re.I)
TRANSITION_PATTERN = re.compile(r"\b(?:transition|framer-motion|view-transition|@keyframes|motion\.)\b", re.I)


@dataclass
class Finding:
    check_id: str
    pillar: str
    severity: Severity
    status: Status
    title: str
    message: str
    evidence: list[str] = field(default_factory=list)
    recommendation: str = ""


@dataclass
class PillarScore:
    key: str
    title: str
    score: int
    passed: int
    warned: int
    failed: int
    manual: int


@dataclass
class AuditReport:
    target: str
    files_scanned: int
    overall_score: int
    grade: str
    pillar_scores: list[PillarScore]
    findings: list[Finding]
    profile: str = "general"

    def to_dict(self) -> dict:
        return asdict(self)


def _detect_profile(root: Path, corpus: list[tuple[Path, str, str]]) -> str:
    """Detect whether the repo looks like a static frontend SPA or a backend/full-stack app."""
    has_backend_code = any(fp.suffix.lower() in BACKEND_EXTENSIONS for fp, _, _ in corpus)
    if has_backend_code:
        return "full-stack"
    pkg_json = root / "package.json"
    if pkg_json.is_file():
        try:
            data = json.loads(pkg_json.read_text(encoding="utf-8", errors="ignore"))
        except (OSError, json.JSONDecodeError):
            return "general"
        deps: set[str] = set()
        for section in ("dependencies", "devDependencies"):
            block = data.get(section)
            if isinstance(block, dict):
                deps.update(block.keys())
        if (deps & STATIC_BUNDLERS) and not (deps & SERVER_FRAMEWORKS):
            return "static-spa"
    return "general"


def _iter_project_files(root: Path) -> tuple[list[Path], list[Path]]:
    """Collect text files (code/config) and raster image files under root."""
    text_files: list[Path] = []
    image_files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORED_DIRS)
        current = Path(dirpath)
        for name in sorted(filenames):
            fp = current / name
            suffix = fp.suffix.lower()
            if suffix in IMG_EXTENSIONS:
                image_files.append(fp)
            elif suffix in CODE_EXTENSIONS or suffix in CONFIG_EXTENSIONS or name in {
                "Dockerfile",
                "docker-compose.yml",
                "docker-compose.yaml",
                ".gitignore",
                ".env.example",
                "nginx.conf",
                "Caddyfile",
            }:
                text_files.append(fp)
    return text_files, image_files


def _rel(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 55:
        return "D"
    return "F"


def _add_finding(
    findings: list[Finding],
    check_id: str,
    status: Status,
    message: str,
    evidence: list[str] | None = None,
) -> None:
    check = CHECK_MAP[check_id]
    findings.append(
        Finding(
            check_id=check.id,
            pillar=check.pillar,
            severity=check.severity,
            status=status,
            title=check.title,
            message=message,
            evidence=(evidence or [])[:5],
            recommendation=check.acceptance,
        )
    )


def audit_directory(
    root: Path,
    *,
    pillar: str | None = None,
    include_polish: bool = True,
) -> AuditReport:
    """Run heuristic static checks across a target codebase directory."""
    resolved = root.resolve()
    text_files, image_files = _iter_project_files(resolved)

    corpus: list[tuple[Path, str, str]] = []
    for fp in text_files:
        try:
            if fp.stat().st_size > MAX_FILE_BYTES:
                continue
            text = fp.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        corpus.append((fp, _rel(resolved, fp), text))

    # Signal buckets
    secret_hits: list[str] = []
    client_secret_hits: list[str] = []
    sql_hits: list[str] = []
    weak_hash_hits: list[str] = []
    cookie_unsafe_hits: list[str] = []
    img_no_lazy_hits: list[str] = []
    img_no_dims_hits: list[str] = []
    fetch_no_timeout_hits: list[str] = []
    raw_print_hits: list[str] = []
    font_sizes: set[str] = set()
    hex_colors: set[str] = set()
    has_frontend = False
    has_search_input = False
    has_test_files = False
    has_ci_files = False
    has_gitignore_env = False
    has_dockerfile_or_k8s = False
    has_lb_config = False

    flags = {
        "redis": False,
        "debounce": False,
        "brotli": False,
        "pagination": False,
        "argon2": False,
        "rbac": False,
        "rate_limit": False,
        "cookie_set": False,
        "queue": False,
        "health": False,
        "circuit": False,
        "idempotency": False,
        "structured_log": False,
        "otel": False,
        "timeout": False,
        "backup": False,
        "rollback": False,
        "p95": False,
        "skeleton": False,
        "optimistic": False,
        "empty_state": False,
        "reduced_motion": False,
        "focus_visible": False,
        "grid": False,
        "transition": False,
    }

    for fp, rel_path, text in corpus:
        suffix = fp.suffix.lower()
        name_lower = fp.name.lower()
        rel_lower = rel_path.lower()

        if "test" in rel_lower or "spec." in name_lower or rel_path.startswith("tests/"):
            has_test_files = True
        if ".github/workflows/" in rel_lower or name_lower in {".gitlab-ci.yml", "jenkinsfile"}:
            has_ci_files = True
        if name_lower == ".gitignore" and re.search(r"^\s*\.env\b", text, re.M):
            has_gitignore_env = True
        if name_lower in {"dockerfile", "docker-compose.yml", "docker-compose.yaml"} or "k8s" in rel_lower:
            has_dockerfile_or_k8s = True
        if name_lower in {"nginx.conf", "caddyfile", "traefik.yml", "vercel.json", "fly.toml", "render.yaml"}:
            has_lb_config = True

        if suffix in FRONTEND_EXTENSIONS:
            has_frontend = True
            if SEARCH_INPUT_PATTERN.search(text):
                has_search_input = True
            for m in IMG_TAG_PATTERN.finditer(text):
                tag = m.group(0)
                if "loading=" not in tag.lower() and not ABOVE_FOLD_IMG_HINT.search(tag):
                    line = text.count("\n", 0, m.start()) + 1
                    img_no_lazy_hits.append(f"{rel_path}:{line}")
                if "width=" not in tag.lower() or "height=" not in tag.lower():
                    line = text.count("\n", 0, m.start()) + 1
                    img_no_dims_hits.append(f"{rel_path}:{line}")

        if suffix in STYLE_EXTENSIONS:
            font_sizes.update(m.group(1).lower() for m in FONT_SIZE_PATTERN.finditer(text))
            hex_colors.update(m.group(0).lower() for m in HEX_COLOR_PATTERN.finditer(text))

        # Avoid flagging test fixtures and documentation for secrets/sql heuristics
        is_test_or_doc = has_test_files and ("test" in rel_lower or "spec." in name_lower)
        if not is_test_or_doc:
            for label, pat in SECRET_PATTERNS:
                for m in pat.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    secret_hits.append(f"{rel_path}:{line} ({label})")
            for m in CLIENT_SECRET_ENV_PATTERN.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                client_secret_hits.append(f"{rel_path}:{line} ({m.group(0)})")
            if suffix in CODE_EXTENSIONS:
                for pat in SQL_INTERP_PATTERNS:
                    for m in pat.finditer(text):
                        line = text.count("\n", 0, m.start()) + 1
                        sql_hits.append(f"{rel_path}:{line}")
                for m in WEAK_HASH_PATTERN.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    weak_hash_hits.append(f"{rel_path}:{line}")
                for m in COOKIE_SET_PATTERN.finditer(text):
                    flags["cookie_set"] = True
                    window = text[m.start() : m.start() + 260]
                    if not COOKIE_SAFE_FLAGS.search(window):
                        line = text.count("\n", 0, m.start()) + 1
                        cookie_unsafe_hits.append(f"{rel_path}:{line}")
                for m in FETCH_CALL_PATTERN.finditer(text):
                    window = text[m.start() : m.start() + 350]
                    if "timeout" not in window.lower() and "signal" not in window.lower():
                        line = text.count("\n", 0, m.start()) + 1
                        fetch_no_timeout_hits.append(f"{rel_path}:{line}")
                if len(raw_print_hits) < 10:
                    for m in PRINT_LOG_PATTERN.finditer(text):
                        line = text.count("\n", 0, m.start()) + 1
                        raw_print_hits.append(f"{rel_path}:{line}")

        # Positive capability signals
        if REDIS_PATTERN.search(text):
            flags["redis"] = True
        if DEBOUNCE_PATTERN.search(text):
            flags["debounce"] = True
        if BROTLI_PATTERN.search(text):
            flags["brotli"] = True
        if PAGINATION_PATTERN.search(text):
            flags["pagination"] = True
        if ARGON2_PATTERN.search(text):
            flags["argon2"] = True
        if RBAC_PATTERN.search(text):
            flags["rbac"] = True
        if RATE_LIMIT_PATTERN.search(text):
            flags["rate_limit"] = True
        if QUEUE_PATTERN.search(text):
            flags["queue"] = True
        if HEALTH_PATTERN.search(text):
            flags["health"] = True
        if CIRCUIT_PATTERN.search(text):
            flags["circuit"] = True
        if IDEMPOTENCY_PATTERN.search(text):
            flags["idempotency"] = True
        if STRUCTURED_LOG_PATTERN.search(text):
            flags["structured_log"] = True
        if OTEL_PATTERN.search(text):
            flags["otel"] = True
        if TIMEOUT_PATTERN.search(text):
            flags["timeout"] = True
        if BACKUP_PATTERN.search(text):
            flags["backup"] = True
        if ROLLBACK_PATTERN.search(text):
            flags["rollback"] = True
        if P95_PATTERN.search(text):
            flags["p95"] = True
        if SKELETON_PATTERN.search(text):
            flags["skeleton"] = True
        if OPTIMISTIC_PATTERN.search(text):
            flags["optimistic"] = True
        if EMPTY_STATE_PATTERN.search(text):
            flags["empty_state"] = True
        if REDUCED_MOTION_PATTERN.search(text):
            flags["reduced_motion"] = True
        if FOCUS_VISIBLE_PATTERN.search(text):
            flags["focus_visible"] = True
        if GRID_PATTERN.search(text):
            flags["grid"] = True
        if TRANSITION_PATTERN.search(text):
            flags["transition"] = True

    heavy_images = [
        f"{_rel(resolved, img)} ({img.stat().st_size // 1024} KB)"
        for img in image_files
        if img.stat().st_size > 250 * 1024
    ]

    profile = _detect_profile(resolved, corpus)
    is_static_spa = profile == "static-spa"

    findings: list[Finding] = []

    # FAST
    _add_finding(
        findings,
        "FAST-01",
        "pass" if flags["redis"] else "manual",
        "Redis/cache integration detected."
        if flags["redis"]
        else (
            "Static SPA detected — caching is typically handled at the CDN/edge."
            if is_static_spa
            else "No Redis caching layer detected; verify hot read paths."
        ),
    )
    if has_search_input and not flags["debounce"]:
        _add_finding(findings, "FAST-02", "warn", "Search input detected without obvious debounce logic.")
    elif flags["debounce"]:
        _add_finding(findings, "FAST-02", "pass", "Debounce logic detected.")
    else:
        _add_finding(findings, "FAST-02", "manual", "No search input detected; verify if autocomplete/filtering exists.")
    if img_no_lazy_hits:
        _add_finding(
            findings,
            "FAST-03",
            "warn",
            f"{len(img_no_lazy_hits)} non-logo `<img>` tag(s) missing `loading='lazy'` (keep hero/logo images eager).",
            img_no_lazy_hits,
        )
    else:
        _add_finding(
            findings,
            "FAST-03",
            "pass" if has_frontend else "manual",
            "No below-the-fold `<img>` tags missing lazy-loading found (brand/hero logos kept eager)."
            if has_frontend
            else "No frontend markup scanned.",
        )
    if heavy_images:
        _add_finding(findings, "FAST-04", "warn", f"{len(heavy_images)} large PNG/JPEG asset(s) (>250 KB) could move to WebP/AVIF.", heavy_images)
    else:
        _add_finding(findings, "FAST-04", "pass", "No oversized PNG/JPEG assets (>250 KB) found.")
    _add_finding(
        findings,
        "FAST-05",
        "pass" if flags["pagination"] else ("manual" if is_static_spa else "warn"),
        "Pagination keywords detected."
        if flags["pagination"]
        else (
            "Static SPA detected — verify pagination on external APIs if lists are fetched."
            if is_static_spa
            else "No pagination patterns detected; check list endpoints."
        ),
    )
    _add_finding(
        findings,
        "FAST-06",
        "manual",
        "Static SPA detected — verify N+1 queries only on any backing API."
        if is_static_spa
        else "N+1 query detection requires runtime profiling or ORM query review (run `/solidify.fast`).",
    )
    _add_finding(
        findings,
        "FAST-07",
        "pass" if flags["brotli"] else ("manual" if is_static_spa else "warn"),
        "Compression middleware/config detected."
        if flags["brotli"]
        else (
            "Static SPA detected — confirm Brotli (`br`) is enabled on your CDN/static host."
            if is_static_spa
            else "No Brotli/compression middleware detected in repo."
        ),
    )

    # UX
    _add_finding(
        findings,
        "UX-01",
        "pass" if flags["skeleton"] else ("warn" if has_frontend else "manual"),
        "Skeleton loader patterns detected." if flags["skeleton"] else ("No skeleton loader patterns found in frontend files." if has_frontend else "No frontend markup scanned."),
    )
    _add_finding(
        findings,
        "UX-02",
        "pass" if flags["optimistic"] else "manual",
        "Optimistic UI patterns detected." if flags["optimistic"] else "Review frequent user mutations for optimistic UI + rollback.",
    )
    if img_no_dims_hits:
        _add_finding(findings, "UX-03", "warn", f"{len(img_no_dims_hits)} `<img>` tag(s) missing explicit `width`/`height` attributes.", img_no_dims_hits)
    else:
        _add_finding(findings, "UX-03", "pass" if has_frontend else "manual", "No `<img>` tags missing explicit dimensions." if has_frontend else "No frontend markup scanned.")
    _add_finding(findings, "UX-04", "manual", "Verify responsive breakpoints (360px, 768px, 1440px) with `/solidify.ux`.")
    _add_finding(
        findings,
        "UX-05",
        "pass" if flags["empty_state"] else ("warn" if has_frontend else "manual"),
        "Empty state handling detected." if flags["empty_state"] else ("No explicit empty state component/copy detected." if has_frontend else "No frontend markup scanned."),
    )
    _add_finding(
        findings,
        "UX-06",
        "pass" if (flags["transition"] and flags["reduced_motion"]) else ("warn" if flags["transition"] else "manual"),
        "Transitions + `prefers-reduced-motion` detected." if (flags["transition"] and flags["reduced_motion"]) else ("Animations detected without `prefers-reduced-motion` safeguard." if flags["transition"] else "No page transitions detected yet."),
    )

    # SECURE
    if weak_hash_hits:
        _add_finding(findings, "SEC-01", "fail", "Weak password/digest hash usage detected (MD5/SHA-1).", weak_hash_hits)
    elif flags["argon2"]:
        _add_finding(findings, "SEC-01", "pass", "Argon2 password hashing detected.")
    else:
        _add_finding(findings, "SEC-01", "manual", "No Argon2id usage detected; verify how passwords are hashed.")

    if secret_hits or client_secret_hits:
        _add_finding(
            findings,
            "SEC-02",
            "fail",
            "Potential hardcoded secret or client-exposed secret env variable detected.",
            secret_hits + client_secret_hits,
        )
    elif not has_gitignore_env:
        _add_finding(findings, "SEC-02", "warn", "No `.env` entry detected in `.gitignore`.")
    else:
        _add_finding(findings, "SEC-02", "pass", "No hardcoded keys found and `.env` is gitignored.")

    _add_finding(
        findings,
        "SEC-03",
        "pass" if flags["rbac"] else ("manual" if is_static_spa else "warn"),
        "Role/permission checks detected."
        if flags["rbac"]
        else (
            "Static SPA detected — enforce RBAC on any backend/BaaS endpoints."
            if is_static_spa
            else "No obvious RBAC/role checks detected; verify authorization guards."
        ),
    )
    if sql_hits:
        _add_finding(findings, "SEC-04", "fail", "Potential dynamic SQL string interpolation detected.", sql_hits)
    else:
        _add_finding(findings, "SEC-04", "pass", "No raw SQL interpolation patterns detected.")

    _add_finding(
        findings,
        "SEC-05",
        "pass" if flags["rate_limit"] else ("manual" if is_static_spa else "warn"),
        "Rate limiting patterns detected."
        if flags["rate_limit"]
        else (
            "Static SPA detected — configure rate limiting at your CDN, WAF, or form endpoint."
            if is_static_spa
            else "No rate limiting middleware/config detected."
        ),
    )
    if cookie_unsafe_hits:
        _add_finding(findings, "SEC-06", "fail", "Cookie setter found without explicit `HttpOnly` flag nearby.", cookie_unsafe_hits)
    elif flags["cookie_set"]:
        _add_finding(findings, "SEC-06", "pass", "Cookie setters include `HttpOnly` hints; verify `Secure` and `SameSite`.")
    else:
        _add_finding(findings, "SEC-06", "manual", "No cookie setters detected; verify auth token/session storage.")

    # SCALABLE
    _add_finding(
        findings,
        "SCALE-01",
        "pass" if (has_dockerfile_or_k8s and flags["health"]) else ("warn" if has_dockerfile_or_k8s else "manual"),
        "Container config + health probe detected." if (has_dockerfile_or_k8s and flags["health"]) else ("Container config found without `/health` endpoint." if has_dockerfile_or_k8s else "No container/replica config detected."),
    )
    _add_finding(
        findings,
        "SCALE-02",
        "pass" if flags["queue"] else "manual",
        "Background job queue detected." if flags["queue"] else "Verify long-running tasks are offloaded to a background queue.",
    )
    _add_finding(
        findings,
        "SCALE-03",
        "manual",
        "Audit sessions, carts, caches, and file uploads for node-local state (`/solidify.scale`).",
    )
    _add_finding(
        findings,
        "SCALE-04",
        "pass" if has_lb_config else "manual",
        "Proxy/load-balancer/platform config detected." if has_lb_config else "Verify load balancer and forwarded header config in deployment.",
    )
    _add_finding(
        findings,
        "SCALE-05",
        "pass" if flags["circuit"] else "manual",
        "Circuit breaker / resilience library detected." if flags["circuit"] else "Add circuit breakers around flaky external dependencies.",
    )
    _add_finding(
        findings,
        "SCALE-06",
        "pass" if flags["idempotency"] else "manual",
        "Idempotency key usage detected." if flags["idempotency"] else "Ensure payment/order POST routes enforce `Idempotency-Key`.",
    )

    # RELIABLE
    _add_finding(
        findings,
        "REL-01",
        "pass" if flags["backup"] else ("manual" if is_static_spa else "warn"),
        "Backup automation references detected."
        if flags["backup"]
        else (
            "Static SPA detected — back up any external form/CMS/data store if applicable."
            if is_static_spa
            else "No automated backup config/runbook detected in repo."
        ),
    )
    if flags["structured_log"]:
        _add_finding(findings, "REL-02", "pass", "Structured logging library detected.")
    elif raw_print_hits:
        _add_finding(findings, "REL-02", "warn", "Ad-hoc `console.log`/`print` calls found without structured logger.", raw_print_hits)
    else:
        _add_finding(findings, "REL-02", "manual", "No structured logging library detected.")
    _add_finding(
        findings,
        "REL-03",
        "pass" if flags["otel"] else ("manual" if is_static_spa else "warn"),
        "OpenTelemetry/tracing/observability SDK detected."
        if flags["otel"]
        else (
            "Static SPA detected — consider lightweight browser error tracking/RUM if needed."
            if is_static_spa
            else "No OpenTelemetry tracing SDK detected."
        ),
    )
    if fetch_no_timeout_hits and not flags["timeout"]:
        _add_finding(findings, "REL-04", "warn", f"{len(fetch_no_timeout_hits)} outbound HTTP call(s) without visible timeout.", fetch_no_timeout_hits)
    elif flags["timeout"]:
        _add_finding(findings, "REL-04", "pass", "Explicit request/client timeout patterns detected.")
    else:
        _add_finding(findings, "REL-04", "manual", "Verify explicit connect/read timeouts on outbound API and DB clients.")
    _add_finding(
        findings,
        "REL-05",
        "pass" if has_test_files else "fail",
        "Test files detected in repository." if has_test_files else "No test files detected in repository.",
    )
    _add_finding(
        findings,
        "REL-06",
        "pass" if (has_ci_files and flags["rollback"]) else ("warn" if has_ci_files else "manual"),
        "CI/CD workflow + rollback references detected." if (has_ci_files and flags["rollback"]) else ("CI workflow found; document/verify automated rollback steps." if has_ci_files else "No CI/CD workflow detected."),
    )
    _add_finding(
        findings,
        "REL-07",
        "pass" if flags["p95"] else "manual",
        "Latency percentile/monitoring references detected." if flags["p95"] else "Configure p95/p99 latency histograms and alert thresholds.",
    )

    # POLISH
    _add_finding(findings, "POLISH-01", "manual", "Review hero visual hierarchy manually (`1 big line, 1 primary button`).")
    _add_finding(
        findings,
        "POLISH-02",
        "pass" if flags["grid"] else "manual",
        "CSS grid layout detected." if flags["grid"] else "Verify consistent 12-column desktop / responsive grid alignment.",
    )
    if len(font_sizes) > 6:
        _add_finding(findings, "POLISH-03", "warn", f"{len(font_sizes)} distinct CSS font-size values detected; consider consolidating.", sorted(font_sizes)[:8])
    elif font_sizes:
        _add_finding(findings, "POLISH-03", "pass", f"Disciplined font-size count ({len(font_sizes)} values detected).")
    else:
        _add_finding(findings, "POLISH-03", "manual", "No CSS font-size declarations scanned.")
    if len(hex_colors) > 12:
        _add_finding(findings, "POLISH-04", "warn", f"{len(hex_colors)} distinct hex colors found; check accent discipline.", sorted(hex_colors)[:8])
    elif hex_colors:
        _add_finding(findings, "POLISH-04", "pass", f"Restrained palette ({len(hex_colors)} hex colors detected).")
    else:
        _add_finding(findings, "POLISH-04", "manual", "No stylesheet hex colors scanned.")
    _add_finding(findings, "POLISH-05", "manual", "If using WebGL/3D hero depth, verify lazy loading and static fallback.")
    _add_finding(
        findings,
        "POLISH-06",
        "pass" if flags["reduced_motion"] else "manual",
        "`prefers-reduced-motion` safeguard detected." if flags["reduced_motion"] else "Ensure any entrance reveal respects `prefers-reduced-motion`.",
    )
    _add_finding(findings, "POLISH-07", "manual", "Review scroll-linked motion for smoothness, contrast, and non-hijacking.")
    _add_finding(
        findings,
        "POLISH-08",
        "pass" if flags["focus_visible"] else ("warn" if has_frontend else "manual"),
        "`:focus-visible` states detected." if flags["focus_visible"] else ("No `:focus-visible` styles detected in frontend/styles." if has_frontend else "No frontend markup scanned."),
    )

    # Filter findings
    active_pillars = [p for p in PILLARS if (pillar == p.key if pillar else (include_polish or p.key != "polish"))]
    active_keys = {p.key for p in active_pillars}
    filtered_findings = [f for f in findings if f.pillar in active_keys]

    pillar_scores: list[PillarScore] = []
    for p in active_pillars:
        pf = [f for f in filtered_findings if f.pillar == p.key]
        passed = sum(1 for f in pf if f.status == "pass")
        warned = sum(1 for f in pf if f.status == "warn")
        failed = sum(1 for f in pf if f.status == "fail")
        manual = sum(1 for f in pf if f.status == "manual")
        auto_total = passed + warned + failed
        if auto_total == 0:
            score = 100
        else:
            raw = (passed * 1.0 + warned * 0.5) / auto_total
            score = round(raw * 100)
        pillar_scores.append(
            PillarScore(
                key=p.key,
                title=p.title,
                score=score,
                passed=passed,
                warned=warned,
                failed=failed,
                manual=manual,
            )
        )

    overall_score = round(sum(ps.score for ps in pillar_scores) / len(pillar_scores)) if pillar_scores else 0
    return AuditReport(
        target=str(resolved),
        files_scanned=len(corpus),
        overall_score=overall_score,
        grade=_grade(overall_score),
        pillar_scores=pillar_scores,
        findings=filtered_findings,
        profile=profile,
    )


def render_markdown_report(report: AuditReport) -> str:
    """Render an AuditReport as clean Markdown suitable for `.solidify/audits/`."""
    lines = [
        "# Solidify Production Readiness Audit",
        "",
        f"- **Target:** `{report.target}`",
        f"- **Detected profile:** `{report.profile}`",
        f"- **Files scanned:** {report.files_scanned}",
        f"- **Automated heuristic score:** **{report.overall_score}/100 (Grade {report.grade})**",
        "",
        "> Note: Heuristic checks surface fast local signals only. Complete `manual` items with the `/solidify.*` agent commands.",
        "",
        "## Pillar Scorecard",
        "",
        "| Pillar | Score | Pass | Warn | Fail | Manual |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for ps in report.pillar_scores:
        lines.append(
            f"| {ps.title} (`{ps.key}`) | {ps.score}% | {ps.passed} | {ps.warned} | {ps.failed} | {ps.manual} |"
        )

    lines.extend(["", "## Findings", ""])
    icon_map = {"pass": "PASS", "warn": "WARN", "fail": "FAIL", "manual": "MANUAL"}
    for f in report.findings:
        lines.append(f"### [{icon_map[f.status]}] `{f.check_id}` — {f.title} ({f.severity})")
        lines.append(f"- **Summary:** {f.message}")
        if f.evidence:
            lines.append("- **Evidence:**")
            for ev in f.evidence:
                lines.append(f"  - `{ev}`")
        if f.status != "pass":
            lines.append(f"- **Acceptance:** {f.recommendation}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
