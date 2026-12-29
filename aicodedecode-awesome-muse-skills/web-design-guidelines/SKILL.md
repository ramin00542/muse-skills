# Web Design Guidelines

Adapted for this Muse from `vercel-labs/web-interface-guidelines` (MIT, Copyright (c) 2025 Vercel Labs) via the curated import in `aicodedecode/awesome-muse-skills` (MIT, Copyright (c) 2026 Abhit Tomar); saved in `ramin00542/muse-skills` at commit ff12f863, upstream commit 7fc5de51, reviewed 2026-12-28, installed 2026-12-29. Text-only; no scripts installed. Review against this vendored checklist, not a live fetch, so results are reproducible.

## When to use

- Use when asked to review UI, check accessibility, audit design/UX or check a site against best practices. This is the audit checklist; `frontend_design` covers creating the design direction, `web_perf_audit` covers deep performance measurement, and `live_visual_verification` covers looking at the rendered result on phone and desktop before calling work done.

## Checklist

- Output terse findings as file:line, grouped by severity; cite the rule, not general taste.
- Accessibility: icon-only buttons need aria-label; form controls need label/aria-label; button for actions, link for navigation, never div onClick; images need alt (empty if decorative); decorative icons aria-hidden; async updates aria-live polite; semantic HTML before ARIA; hierarchical headings and skip link.
- Focus: visible focus-visible ring; never remove outline without replacement; sticky headers must not cover the focused element.
- Forms: autocomplete and meaningful name, correct type/inputmode, never block paste, clickable labels, inline errors with focus moved to the first error, placeholders show a pattern and end with an ellipsis character.
- Animation: honor prefers-reduced-motion; animate transform/opacity only; never transition all; interruptible; autoplay over 5s needs pause/stop.
- Typography/content: ellipsis character not three dots, tabular numbers in columns, balanced headings, containers handle very long text (truncate/line-clamp, min-w-0), designed empty states.
- Images/performance: explicit width/height against layout shift, lazy below fold, priority above fold, virtualize long lists, no layout reads in render, preconnect/font preload where it pays.
- Navigation/state: URL reflects filters/tabs/pagination, real links for cmd-click, destructive actions need confirmation or undo.
- Touch/layout: touch-action manipulation, safe-area insets for full-bleed, no unwanted horizontal scroll, tap targets and keyboard alternatives for drag/hover gestures, sparing autoFocus (never mobile).
- Theming and RTL: color-scheme declared, theme-color matches background, dark mode checked, Persian RTL layout mirrored correctly with logical properties (margin-inline-start, inset-inline, text-align: start) rather than physical left/right.
- This user's standing rules: no emoji in site design, SVG icons only, and control/filter panels collapsed by default on phone and desktop alike so they never fill the first screen.
