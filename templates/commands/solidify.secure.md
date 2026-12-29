---
description: "Harden application security: Argon2id, server-side API keys, RBAC, SQLi prevention, rate limiting, and secure cookies."
---

# /solidify.secure

Run the **Make It Secure** pillar (`SEC-01`–`SEC-06`) before exposing the application to real users.

## Arguments & Scope
- Optional arguments: target path/module, specific check IDs (e.g., `SEC-03 SEC-04`), or `audit-only` (report findings with `file:line` without editing code).
- Read `.solidify/memory/standards.md` first for auth architecture, compliance scope, and any explicitly documented exceptions.

## Discovery & Baseline
1. Run `solidify audit . --pillar secure` (if the CLI is available) as a fast starting scan — never rely on keyword checks alone; inspect actual auth, middleware, query, cookie, and secret-loading paths.
2. Inspect password/auth handlers, token/cookie helpers, every mutating or sensitive route/resolver, DB/ORM query builders and raw SQL, rate-limit/proxy configuration, frontend env usage, `.gitignore`, `.env.example`, and CI secret scanning.

## Checks to Audit & Harden
1. **SEC-01 — Argon2id Hashing:**
   - Replace plaintext, MD5, SHA-1, or fast SHA-256/512 password hashes with **Argon2id** (`m=65536 KiB, t>=2, p>=1`) with per-password random salt.
   - If existing users have bcrypt/scrypt hashes, support transparent verification + automatic rehash to Argon2id on next successful login (do not break existing logins).
   - Use constant-time comparison for tokens, reset codes, webhook signatures, and digests.
2. **SEC-02 — Hide API Keys:**
   - Check frontend bundles, client components, public env prefixes (`NEXT_PUBLIC_`, `VITE_`, `REACT_APP_`, `PUBLIC_`, `EXPO_PUBLIC_`), logs, Dockerfiles, and git-tracked `.env` files for private keys, service-role tokens, or DB credentials.
   - Move secret-bearing calls strictly server-side behind authenticated endpoints, ensure `.env*` (except `.env.example`) is in `.gitignore`, and keep only safe placeholders in `.env.example`.
   - Flag **every** secret previously committed to git history for immediate **rotation** (deleting from `HEAD` does not revoke it).
3. **SEC-03 — Add RBAC (Roles):**
   - Enforce **deny-by-default** server-side authentication + role/permission + resource **ownership** checks (prevent IDOR/BOLA) on every protected/mutating endpoint, background trigger, and file download route.
   - Prevent mass-assignment (explicitly allowlist writable fields like never letting clients set `role`, `is_admin`, `tenant_id`, or `price`).
   - Never rely on hidden frontend buttons or client-supplied user/tenant IDs for authorization.
4. **SEC-04 — Stop SQL Injection:**
   - Eliminate every dynamic SQL string concatenation, f-string, `%`-formatting, or template literal containing external input (including raw ORM escapes like `raw()`, `text()`, `whereRaw()`, `$queryRawUnsafe()`).
   - Use parameterized queries or safe ORM builders everywhere; strictly allowlist dynamic identifiers (`ORDER BY` columns, sort direction, table/field names) and escape `LIKE` wildcards where user input shouldn't act as pattern syntax.
5. **SEC-05 — Rate Limiting:**
   - Add tiered rate limiting returning HTTP `429 Too Many Requests` + `Retry-After` on auth/login/signup/password-reset/OTP (`5–10/min`), write mutations, search, public APIs, and expensive/AI endpoints.
   - Key limits appropriately (IP + account/user ID where relevant), back with Redis/shared store for multi-instance deployments, and trust `X-Forwarded-For` **only** from configured proxy hops to prevent IP-spoofing bypasses.
6. **SEC-06 — Secure Cookies:**
   - Configure all auth/session cookies with `HttpOnly`, `Secure` (production HTTPS), `SameSite=Lax` or `Strict` (document any cross-site `None` exception), explicit `Max-Age`/`Expires`, and narrow `Path`/`Domain`.
   - Rotate session IDs on login and privilege changes (session fixation prevention), invalidate server-side sessions on logout, and enforce CSRF protection (synchronizer token / double-submit + `Origin`/`Referer` check) wherever cookie auth is used.

## Guardrails
- **Never** print, echo, log, or commit discovered raw secret values — redact to variable name and `file:line` only.
- Do not break existing user logins, API auth flows, or local HTTP dev unexpectedly (gate `Secure` cookie flag cleanly by environment, defaulting safe in production).
- Add regression tests proving unauthorized (`401`), forbidden/cross-user (`403`), rate-limited (`429`), cookie header flags, SQL-injection payload safety, and Argon2id hashing/verification behavior.
- Update only fully verified checks in `.solidify/checklists/production-readiness.md`, keeping the exact `- [x] **SEC-XX**` syntax.

## Output & Next Step
Summarize fixes, new security regression tests and their results, any secrets requiring immediate human **rotation**, and any remaining gaps (recommend `/solidify.verify` or `solidify audit . --pillar secure --fail-on fail`).
