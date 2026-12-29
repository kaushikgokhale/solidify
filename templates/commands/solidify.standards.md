---
description: "Define or update project production standards, SLOs, and non-negotiable launch guardrails."
---

# /solidify.standards

Establish the project's production bar in `.solidify/standards.md` (Solidify's equivalent of Spec Kit's `constitution.md`).

## Instructions
1. Inspect the repository (stack, framework, database, deployment manifests, existing tests, CI configs).
2. Read `.solidify/standards.md` (or `.solidify/templates/standards-template.md` if missing).
3. Ask the user only for details that cannot be inferred from the repo (expected scale, data sensitivity, compliance requirements, waived checks).
4. Fill in concrete, testable values — replace every `TBD` and `[PROJECT_NAME]` placeholder:
   - Service profile (stack, DB, hosting, sensitivity, expected traffic)
   - SLOs (p95 latency, 5xx error rate, availability, LCP, CLS, outbound timeout)
   - Non-negotiable security, scalability, reliability, and UX rules
   - Explicit exceptions (if any) with check ID, rationale, owner, and expiry date
5. Save `.solidify/standards.md` and summarize what changed plus any open decisions.

## Guardrails
- Do not soften security criticals (`SEC-01`–`SEC-06`) silently; require an explicit documented exception.
- Align with existing Spec Kit `.specify/constitution.md` if present.
