---
description: "Elevate UI craft: hierarchy, 12-column grid, 3-step type scale, one accent color, depth hero, staggered reveal, scroll motion, micro-interactions."
---

# /solidify.polish

Run the optional **Make It Polished** pillar (`POLISH-01`–`POLISH-08`) to turn a working interface into a sharp, cohesive, intentional product experience.

## Checks to Audit & Refine
1. **POLISH-01 — Visual Hierarchy:** One big focal headline, concise supporting copy, one unmistakable primary button above the fold. Demote competing CTAs and clutter.
2. **POLISH-02 — 12-Column Grid:** Align sections, headers, cards, and forms to a shared responsive grid (e.g., 12 columns on desktop) with consistent max-width and gutters.
3. **POLISH-03 — Type Scale:** Consolidate scattered font sizes into a disciplined 3–5 step scale (e.g., display / heading / body / UI label, such as `72 / 32 / 17 / 15`) using design tokens.
4. **POLISH-04 — One Accent Color:** Quiet the surrounding chrome with cohesive neutrals and reserve one primary accent color for key actions, active indicators, and focus rings (keep semantic error/success/warning distinct).
5. **POLISH-05 — Depth / Hero Visual:** Where appropriate for marketing/landing pages, add subtle layered depth (glass cards, 3D/WebGL hero) with lazy loading and a fast static fallback. Skip on data-dense internal tools if it hurts speed.
6. **POLISH-06 — Staggered Reveal:** Introduce crisp, fast staggered entrance choreography (`< 600ms` total) for key hero text/cards while ensuring readable initial render and full `prefers-reduced-motion` bypass.
7. **POLISH-07 — Scroll-Linked Motion:** Add restrained compositor-only scroll transitions (e.g., floating pill navbar, subtle dark-to-light section transition) without scroll hijacking or contrast regressions.
8. **POLISH-08 — Micro-Interactions:** Ensure every interactive control (button, link, input, card, tab) answers back with tactile hover, `:focus-visible`, active, disabled, and loading states.

## Guardrails
- Never regress LCP, CLS, accessibility contrast (WCAG AA), or keyboard navigation for visual effects.
- Always honor `prefers-reduced-motion: reduce`.
- Update verified items in `.solidify/checklists/production-readiness.md`.
