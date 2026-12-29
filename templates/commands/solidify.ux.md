---
description: "Audit and improve perceived speed & UX resilience: skeletons, optimistic UI, CLS, responsive layouts, empty states, transitions."
---

# /solidify.ux

Run the **Make It Look Good** pillar (`UX-01`–`UX-06`) so the app feels fast, calm, predictable, and usable across every screen size and network state.

## Arguments & Scope
- Optional arguments: target path/routes/components, specific check IDs (e.g., `UX-03 UX-04`), or `audit-only` (report findings with `file:line` without editing code).
- Read `.solidify/memory/standards.md` first for CLS/LCP targets, supported viewports, and any `N/A` exceptions (e.g., API-only repos).

## Discovery & Baseline
1. Run `solidify audit . --pillar ux` (if the CLI is available) as an initial signal — note responsive behavior and perceived-speed flows always require manual code inspection.
2. Inspect routes/pages, async data hooks/loaders, mutation handlers, media/embed/font definitions, global CSS/layout breakpoints, tables/forms/modals, and motion/transition styles.

## Checks to Audit & Harden
1. **UX-01 — Skeleton Loaders:**
   - Replace blank flashes and bare centered spinners on async views taking `> 150ms` with layout-matched skeleton loaders whose geometry mirrors final cards, lists, or tables.
   - Delay skeleton flicker on near-instant loads where practical, and expose accessible loading states (`aria-busy="true"`, screen-reader announcement).
2. **UX-02 — Optimistic UI:**
   - For low-risk, reversible, frequent mutations (likes, toggles, bookmarks, status flips, reorders), update UI immediately, reconcile with the server response, and roll back cleanly with clear error feedback (toast/inline message) on failure.
   - **Never** use optimistic success for irreversible, destructive, or financial operations (payments, account deletion, permission grants) — show explicit pending state instead.
3. **UX-03 — Stop Layout Shifts:**
   - Reserve explicit `width`/`height`, `aspect-ratio`, or `min-height` containers for images, videos, iframes, charts, ads, and async banners (`CLS < 0.1`).
   - Prevent web-font reflow jumps (`font-display: swap` with metric-compatible fallback/size-adjust where available) and ensure dynamic toasts/errors/inline validation do not shove primary action buttons during clicks.
4. **UX-04 — Responsive Layouts:**
   - Inspect mobile (`360px`–`430px`), tablet (`768px`), and desktop (`1280px`–`1440px+`) for horizontal overflow, clipped controls, broken sticky headers, unreadable type, and tap targets `>= 44×44px`.
   - Wrap wide data tables in intentional horizontal scroll containers or stack as cards on narrow screens; prefer `dvh` over `100vh` for full-height mobile views and respect safe-area insets where needed.
5. **UX-05 — Empty States:**
   - Ensure every list, table, feed, dashboard, inbox, and search/filter view distinguishes **loading**, **error (with retry)**, **true zero-data** (onboarding message + primary CTA), and **no matching search/filter results** (clear-filters action).
6. **UX-06 — Page Transitions:**
   - Add crisp `150–300ms` compositor-only (`transform` / `opacity`) transitions for route changes, drawers, tabs, and modals.
   - Avoid animating layout properties (`width`, `height`, `top`, `left`, `margin`), and always wrap motion in `@media (prefers-reduced-motion: reduce)` fallbacks.

## Verification & Output
- Unless running in `audit-only` mode, apply focused updates matching the project's existing design system and component library.
- Add/update component or E2E tests covering loading/empty/error states, optimistic rollback on rejected requests, and reduced-motion behavior where feasible.
- Verify no horizontal overflow and layout stability visually or via Lighthouse/browser tests when available; clearly list any manual viewport checks the user should still perform.
- Update only fully verified checks in `.solidify/checklists/production-readiness.md`, keeping the exact `- [x] **UX-XX**` syntax.
- Summarize edits, before/after UX states, and remaining manual visual checks (suggest `/solidify.polish` next if design craft is enabled).
