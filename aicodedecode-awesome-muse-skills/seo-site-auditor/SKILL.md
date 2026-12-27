# SEO Site Auditor

Adapted for this Muse from the original `seo-site-auditor` skill in `aicodedecode/awesome-muse-skills` (MIT, commit 814bd3c, installed 2026-12-27 at the user's request).

## When to use

- Use this skill for a pre-launch SEO review, a traffic drop, pages missing from search, a site migration, or a periodic technical health check.

## Audit order

- Check crawlability first. Read robots.txt, meta robots, status codes and redirect chains, and confirm key content exists in rendered HTML rather than only after JavaScript runs.
- Check indexability. Look for accidental `noindex`, canonical tags that are absolute and self-referencing where appropriate, and a sitemap that lists only live indexable URLs.
- Audit the top pages for unique descriptive titles, meta descriptions that earn clicks, one clear H1, logical heading order, Open Graph and Twitter cards, descriptive image alt text and image dimensions that prevent layout shift.
- Validate structured data as JSON-LD that matches visible page content. Never mark up content users cannot see.
- Measure Core Web Vitals per page template with field data where available. Identify the largest contentful paint element and fix image, font and script weight before chasing scores.
- Review content signals. Find thin and duplicate pages, keyword cannibalization between pages targeting the same query, and important pages buried deep in internal linking.
- For migrations, map every old URL to its new URL with permanent redirects before launch, and check that staging `noindex` settings never leak to production.

## Prioritize and report

- Score findings by traffic at stake against effort. Fix indexing blockers first, then high-impact quick wins such as titles and canonicals, then structural speed and linking work, then content consolidation.
- Report evidence for each finding with the affected URLs, the observed value and the fix. Separate verified problems from hypotheses that need Search Console data.
- Use Search Console as the source of truth for index coverage and queries when the user provides access. A rough `site:` search is only a sanity check.
- Do not download or run crawler packages by default. Use browser checks and plain HTTP reads for small sites, and ask before installing audit tooling for a large crawl.
- For Persian or other right-to-left sites, also check language and direction attributes, hreflang where multiple languages exist, and that titles and descriptions render correctly in search snippets.
