---
description: "Harden application security: Argon2id, server-side API keys, RBAC, SQLi prevention, rate limiting, and secure cookies."
---

# /solidify.secure

Run the **Make It Secure** pillar (`SEC-01`–`SEC-06`) before exposing the application to real users.

## Checks to Audit & Harden
1. **SEC-01 — Argon2id Hashing:** Replace plaintext, MD5, SHA-1, or unsalted hashes with **Argon2id** (`m=65536 KiB, t>=2, p>=1`). If migrating from bcrypt/scrypt, rehash transparently on next successful login. Use constant-time comparisons.
2. **SEC-02 — Hide API Keys:** Verify no private keys, service-role tokens, or credentials exist in frontend code, public env prefixes (`NEXT_PUBLIC_`, `VITE_`, `REACT_APP_`), or git-tracked `.env` files. Move secret calls strictly server-side, ensure `.env` is gitignored, and provide placeholders in `.env.example`.
3. **SEC-03 — Add RBAC (Roles):** Enforce deny-by-default server-side authentication + role/permission + ownership checks (e.g., `admin`, `editor`, `viewer`) on every protected/mutating route. Never rely on hidden UI controls alone.
4. **SEC-04 — Stop SQL Injection:** Eliminate every dynamic SQL string concatenation, f-string, or template literal containing external input. Use parameterized queries or safe ORM builders, and allowlist dynamic sort/column names.
5. **SEC-05 — Rate Limiting:** Add rate limiting returning HTTP `429` + `Retry-After` on login/signup/password-reset (`5–10/min`), public APIs, search, and expensive endpoints. Back limits with Redis/shared store for multi-instance deployments.
6. **SEC-06 — Secure Cookies:** Configure all auth/session cookies with `HttpOnly`, `Secure` (production), `SameSite=Lax` or `Strict`, explicit expiry, and session rotation on privilege change. Verify CSRF defenses where cookie auth is used.

## Guardrails
- Never expose or echo discovered secret values in chat, logs, or commits.
- Always flag leaked secrets for immediate **rotation** — deleting from `HEAD` alone is insufficient.
- Add tests covering unauthorized (`401`), forbidden (`403`), rate-limited (`429`), cookie flags, and SQL-safe queries.
- Update verified items in `.solidify/checklists/production-readiness.md`.
