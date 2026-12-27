# Cloudflare Pro

Adapted for this Muse from the original `cloudflare-pro` skill in `aicodedecode/awesome-muse-skills` (MIT, commit 814bd3c, installed 2026-12-27 at the user's request).

## When to use

- Use this skill for Cloudflare Workers, Pages, DNS, CDN caching, WAF, R2, D1, KV, Queues and Zero Trust work, and for debugging edge caching or false-positive blocks.

## Workers and Pages

- Use Workers for fast edge logic such as request transformation, redirects, auth checks, lightweight APIs and scheduled triggers. Respect CPU time limits and keep code small. Long or heavy compute belongs elsewhere.
- Use Pages for static sites with preview deployments, and Pages Functions only for the dynamic routes that need them. Keep a public site and a secret-holding scheduler Worker as separate projects.
- Match storage to consistency needs. KV is eventually consistent and suits config and flags. D1 suits small read-heavy relational data. R2 suits object storage with zero egress fees.
- For a cron-triggered Worker, implement a `scheduled` handler, add the cron trigger in the dashboard or configuration, and verify in Observability logs that the handler actually fired. A deployed Worker URL returning a healthy message does not prove the cron runs.
- Read tokens and keys only from secret bindings such as `env.GITHUB_TOKEN`. Never paste a token into Worker code, configuration files or chat. When guiding the user through the dashboard, name the exact field for the key name, the field for the value, the Secret toggle and the Production environment, since cron triggers run on Production.
- Make scheduled dispatch idempotent. Check for an already-active downstream run and for fresh output before triggering again, and log the downstream response status without logging the secret.

## DNS, caching and TLS

- Proxy public hostnames through Cloudflare and keep origin addresses out of DNS-only records and certificate history. Restrict origin inbound traffic to Cloudflare ranges where an origin exists.
- Use Full (strict) TLS with a valid origin certificate. Enable HSTS only after mixed content is ruled out.
- Cache static assets aggressively, keep HTML short or bypassed, and bypass or carefully key APIs so personalized responses are never shared. Invalidate with cache tags or targeted purges instead of constant full purges.
- Roll the WAF out in log or simulate mode first, tune false positives, then enforce. Rate-limit login and expensive endpoints, and allowlist known good crawlers and monitors.
- Pair any Tunnel hostname with an Access policy. A tunnel without identity checks exposes the internal app to anyone with the hostname.

## Verify

- Check the live hostname, response headers, cache status and Worker logs after a change. Distinguish a dashboard setting being saved from the deployed behavior changing.
- Monitor cache hit ratio, Worker errors and CPU, WAF events and origin health separately. Cloudflare being healthy does not prove the origin is.
