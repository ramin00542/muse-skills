# Web Performance Audit

Adapted for this Muse from the official `web-perf` skill in `cloudflare/skills` (Apache-2.0, commit 632f781, vetted and installed 2026-12-27). The upstream MCP setup instructions and skill-feedback posting flow are deliberately not included; use the browser and performance tools already available, and never change MCP configuration without the user's explicit scope.

## When to use

- Auditing, diagnosing or optimizing website loading and interaction performance, Core Web Vitals and Lighthouse performance scores. Verify current thresholds and tooling behavior from web.dev, Chrome DevTools docs and Lighthouse scoring docs instead of relying on memory.

## Guidelines

- Verify claims against network requests, DOM or codebase before stating them; confirm something is unused before recommending removal.
- Quantify impact with estimated savings; do not prioritize 0 ms issues. Be specific ("compress hero.png (450KB) to WebP"), prioritize ruthlessly, and say so when a page is already excellent (for example 200 ms LCP and 0 CLS).

## Workflow

1. Performance trace: load the target page and record a cold-load trace with reload. If trace tools are unavailable, continue with source/network analysis and state which measurements could not be collected.
2. Core Web Vitals: extract LCP breakdown (TTFB, resource load, render delay), CLS culprits (undimensioned images, injected content, font swaps), render-blocking resources, document latency and network dependency chains. Reference thresholds (good / needs-improvement / poor): TTFB <800 ms / <1.8 s / >1.8 s; FCP <1.8 s / <3 s / >3 s; LCP <2.5 s / <4 s / >4 s; INP <200 ms / <500 ms / >500 ms; TBT <200 ms / <600 ms / >600 ms; CLS <0.1 / <0.25 / >0.25; Speed Index <3.4 s / <5.8 s / >5.8 s.
3. Network analysis: render-blocking JS/CSS in `<head>` without async/defer/media; late-discovered resource chains; missing preloads for critical fonts/images/scripts; weak `Cache-Control`/`ETag`/`Last-Modified`; large uncompressed bundles; unused preconnects (verify zero requests to the origin before recommending removal).
4. Accessibility snapshot: missing/duplicate ARIA ids, contrast failures (WCAG AA 4.5:1 normal text, 3:1 large), focus traps or missing focus indicators, interactive elements without accessible names.
5. Codebase analysis (skip for third-party sites without access): detect framework/bundler from config files; check tree-shaking and barrel-file re-exports; unused JS/CSS and CSS-in-JS overhead; polyfill weight (`core-js`, browserslist); compression/minification and whether source maps are exposed in production.

## Output

- Core Web Vitals summary table (metric, value, rating), top issues prioritized by estimated impact, specific actionable recommendations with code/config changes, and codebase findings when applicable.
