---
description: "Elevate UI craft: hierarchy, 12-column grid, type scale, one accent color, depth hero, staggered reveal, scroll motion, micro-interactions."
---

# /solidify.polish

Run the optional **Make It Polished** pillar (`POLISH-01`–`POLISH-08`) to turn a functional interface into a sharp, cohesive, intentional product experience.

## Arguments & Scope
- Optional arguments: target pages/components/stylesheets, specific check IDs (e.g., `POLISH-01 POLISH-04`), or `audit-only` (report findings with `file:line` without editing code).
- Check `.solidify/config.json` (`include_polish`) and `.solidify/memory/standards.md`. If this is an API/CLI-only repo with no UI, report `POLISH-01`–`POLISH-08` as `N/A` and make no unnecessary changes.

## Discovery & Baseline
1. Run `solidify audit . --pillar polish` (if the CLI is available) for initial CSS token counts (font sizes, hex colors, reduced-motion, `:focus-visible`).
2. Inspect design tokens/CSS variables/Tailwind config, global typography, layout containers/grid utilities, primary landing/app views, hero visuals, animation utilities, and shared interactive primitives (buttons, inputs, links, tabs, cards).

## Checks to Audit & Refine
1. **POLISH-01 — Visual Hierarchy:**
   - Give every key view (especially hero/above-the-fold) one unmistakable focal headline, concise supporting copy, and **one** dominant primary button; visually demote secondary actions and remove competing badges or clutter.
2. **POLISH-02 — 12-Column Grid:**
   - Align page headers, sections, cards, and forms to a shared responsive grid (e.g., 12 columns on desktop) with consistent container max-width, fluid gutters, and predictable vertical rhythm — eliminate arbitrary one-off pixel offsets.
3. **POLISH-03 — Type Scale:**
   - Consolidate scattered font sizes into a disciplined 3–5 step scale using design tokens (e.g., display / heading / body / UI label, optionally using `clamp()` for fluid headings).
   - Keep body copy readable (`15–17px`, line-height `~1.5–1.6`, measure `60–75ch`) and pair font weights and letter-spacing deliberately.
4. **POLISH-04 — One Accent Color:**
   - Quiet surrounding chrome with cohesive neutral surfaces/borders/text tokens and reserve **one** primary accent color for key CTAs, active indicators, and focus rings (keep semantic error/success/warning colors distinct).
   - Verify WCAG AA contrast (`>= 4.5:1` normal text, `>= 3:1` large text and UI controls) across light and dark modes if both exist.
5. **POLISH-05 — Depth / Hero Visual:**
   - On marketing/landing pages where it genuinely elevates clarity, add subtle layered depth (surface elevation, glass/gradient accent, or lazy-loaded 3D/WebGL hero) with a fast static fallback, off-screen pause, and tight bundle budget.
   - Skip heavy hero effects on data-dense internal tools or anywhere they degrade LCP/battery life.
6. **POLISH-06 — Staggered Reveal:**
   - Add subtle, fast staggered entrance choreography (`< 600ms` total) for key hero text or cards.
   - Keep initial content readable if JS is slow or fails (avoid permanent `opacity: 0` traps), never block interaction, and bypass completely under `prefers-reduced-motion: reduce`.
7. **POLISH-07 — Scroll-Linked Motion:**
   - Where appropriate, add restrained compositor-only scroll transitions (`transform`/`opacity` or CSS scroll-driven animations, e.g., subtle floating nav or section tone shift).
   - Never hijack native scrolling, avoid jarring parallax, and confirm text contrast stays WCAG AA throughout every transition state.
8. **POLISH-08 — Micro-Interactions:**
   - Ensure every interactive control (button, link, input, card, tab, toggle) responds cleanly with tactile hover, clear `:focus-visible` ring (never remove focus outlines without a visible replacement), active press feedback, disabled styling, and loading states that prevent double submission.

## Guardrails
- Never regress LCP, CLS, WCAG AA contrast, keyboard navigation, or form usability for visual flair.
- Always honor `prefers-reduced-motion: reduce`.
- Reuse the project's existing styling system and tokens rather than introducing a competing CSS framework.
- Update only fully verified checks in `.solidify/checklists/production-readiness.md`, keeping the exact `- [x] **POLISH-XX**` syntax.

## Output & Next Step
Summarize visual/token refinements (including before/after font-size and color-token counts when applicable), accessibility/motion checks performed, and any manual browser review items. Then recommend `/solidify.verify`.
