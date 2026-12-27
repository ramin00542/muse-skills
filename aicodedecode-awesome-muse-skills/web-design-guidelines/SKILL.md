---
name: web-design-guidelines
description: Review UI code against web interface guidelines — accessibility, focus states, forms, animation, typography, performance, navigation, touch and theming. Use when asked to review UI, check accessibility, audit design/UX or check a site against best practices.
---
# Web Design Guidelines
Source: adapted from vercel-labs/web-interface-guidelines via aicodedecode/awesome-muse-skills curated import, reviewed 2026-12-28. Trending board rank 3. Review against this vendored checklist, not a live fetch, so results are reproducible.
- Output terse findings as file:line, grouped by severity; cite the rule, not general taste.
- Accessibility: icon-only buttons need aria-label; form controls need label/aria-label; button for actions, link for navigation, never div onClick; images need alt (empty if decorative); decorative icons aria-hidden; async updates aria-live polite; semantic HTML before ARIA; hierarchical headings and skip link.
- Focus: visible focus-visible ring; never remove outline without replacement; sticky headers must not cover the focused element.
- Forms: autocomplete and meaningful name, correct type/inputmode, never block paste, clickable labels, inline errors with focus moved to the first error, placeholders show a pattern and end with ellipsis.
- Animation: honor prefers-reduced-motion; animate transform/opacity only; never transition all; interruptible; autoplay over 5s needs pause/stop.
- Typography/content: ellipsis character not three dots, tabular numbers in columns, balanced headings, containers handle very long text (truncate/line-clamp, min-w-0), designed empty states.
- Images/performance: explicit width/height against layout shift, lazy below fold, priority above fold, virtualize long lists, no layout reads in render, preconnect/font preload where it pays.
- Navigation/state: URL reflects filters/tabs/pagination, real links for cmd-click, destructive actions need confirmation or undo.
- Touch/layout: touch-action manipulation, safe-area insets for full-bleed, no unwanted horizontal scroll, tap targets and keyboard alternatives for drag/hover gestures, sparing autoFocus (never mobile).
- Theming: color-scheme declared, theme-color matches background, dark mode checked, Persian RTL layout mirrored correctly with logical properties.
