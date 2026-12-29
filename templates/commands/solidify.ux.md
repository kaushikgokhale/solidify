---
description: "Audit and improve perceived speed & UX resilience: skeletons, optimistic UI, CLS, responsive layouts, empty states, transitions."
---

# /solidify.ux

Run the **Make It Look Good** pillar (`UX-01`–`UX-06`) so the app feels fast, calm, and reliable on every screen.

## Checks to Audit & Harden
1. **UX-01 — Skeleton Loaders:** Replace blank screens and jarring spinners on views taking `> 150ms` with layout-matched skeleton loaders and accessible loading announcements.
2. **UX-02 — Optimistic UI:** For low-risk reversible mutations (likes, toggles, bookmarks, status flips), update UI immediately, reconcile with server responses, and roll back cleanly with user feedback on failure.
3. **UX-03 — Stop Layout Shifts:** Reserve explicit `width`/`height` or `aspect-ratio` containers for images, videos, embeds, ads, and async banners (`CLS < 0.1`). Ensure buttons never jump before clicks.
4. **UX-04 — Responsive Layouts:** Check mobile (`360px`–`430px`), tablet (`768px`), and desktop (`1280px+`) for overflow, clipped controls, readable typography, and touch targets `>= 44px`.
5. **UX-05 — Empty States:** Ensure every list, dashboard, inbox, and search-results view renders a purposeful empty state with concise copy and a clear primary CTA.
6. **UX-06 — Page Transitions:** Add crisp `150–300ms` compositor-only (`transform`/`opacity`) route and modal transitions, and always respect `prefers-reduced-motion: reduce`.

## Output
- Apply focused UI/component updates following the project's existing design system.
- Document any before/after states or manual checks needed.
- Update verified items in `.solidify/checklists/production-readiness.md`.
