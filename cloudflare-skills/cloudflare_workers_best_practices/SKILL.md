# Cloudflare Workers Best Practices

Adapted for this Muse from the official `workers-best-practices` skill and its references in `cloudflare/skills` (Apache-2.0, commit 632f781, vetted and installed 2026-12-27). The upstream MCP server and skill-feedback posting flow are deliberately not included.

## When to use

- Writing, reviewing or configuring production Cloudflare Workers. Prefer retrieval over memory: verify APIs, configuration, runtime behavior and limits against current Cloudflare docs, the project's installed versions, generated types and Wrangler compatibility settings.

## Configuration

- Compatibility date: today for new Workers; update existing ones periodically after reviewing compatibility changes and running tests. Enable `nodejs_compat` when code or libraries need Node.js built-ins; confirm it in config, since test tooling may auto-inject it and hide its absence.
- Prefer `wrangler.jsonc`. Generate binding types with `wrangler types`; never hand-write an `Env` interface that duplicates bindings, and flag `any`/`unknown` on bindings or handler parameters.
- Binding-code consistency: every `env.X` in code has a matching config binding with the exact case-sensitive name; Durable Object `class_name` matches the exported class and has its migration entry.
- Secrets never appear in config or source; use Wrangler secrets and access via `env`. Non-secret config goes in `vars`. Keep `.env` git-ignored.
- Observability for production: enable Workers Logs and Traces (`observability.enabled` and `observability.traces.enabled`; the top-level setting alone does not enable traces), set sampling for the workload, and log structured JSON via `console.log(JSON.stringify({...}))`, errors via `console.error`.
- Placement: for multiple sequential queries to one regional database, configure explicit placement matching the provider/region; Hyperdrive pooling alone does not place the Worker. Ask for missing location information instead of guessing.

## Runtime patterns

- Stream large or unbounded bodies (`response.body`, `TransformStream`); buffering with `await response.text()`/`arrayBuffer()` can exhaust the 128 MB memory limit. Small bounded JSON is fine to buffer.
- Every promise is awaited, returned, or attached to `ctx.waitUntil()`; floating promises drop work and swallow errors. Never destructure `ctx` (`const { waitUntil } = ctx` loses the receiver).
- No module-level mutable request state: isolates are reused across requests, so it leaks data and causes I/O ownership errors. Pass request state explicitly.
- Use bindings (KV, R2, D1, Queues, Workflows, service bindings) instead of Cloudflare REST API calls or public Worker URLs. Queues decouple producer/consumer (at-least-once); Workflows persist each step for multi-step durable work. External databases go through Hyperdrive with a fresh client per request.
- Watch CPU limits: heavy synchronous work (large JSON parsing, compute-intensive crypto) can terminate the request; chunk it, offload to Queues/Workflows, or use WebAssembly.
- Zod users: 4.5.0 or later, older versions retain far more heap per schema.

## Platform API checks

- Bindings: `env.X` in module export handlers (`fetch`, `scheduled`, `queue`, `email`); `this.env.X` inside platform base classes (`WorkerEntrypoint`, `DurableObject`, `Workflow`, `Agent`). Flag the reverse.
- Platform classes use `extends`, not `implements`; verify import paths (`cloudflare:workers` vs `cloudflare:workflows`), generic parameters (`DurableObject<Env>`), `ExecutionContext` as third handler parameter, and `fetch()` returning `Promise<Response>`.
- Serialization differs per boundary: Queue `contentType` rules, Workflow step results, Durable Object storage (structured clone) vs SQL bound parameters, WebSocket message types. Check the specific API instead of applying one rule everywhere.

## Security and errors

- No hardcoded secrets; no `Math.random()` for security-sensitive values (use `crypto.randomUUID()` / `crypto.getRandomValues()`). Compare secrets with `crypto.subtle.timingSafeEqual()` after hashing both sides to fixed size.
- Explicit try/catch with structured error responses; `ctx.passThroughOnException()` as general error handling hides failures.

## Validation

- Use the project's existing checks: type-check binding/handler changes, run relevant runtime tests (Workers-runtime tests such as `@cloudflare/vitest-plugin` catch what Node tests miss, including nullable binding results). A narrow edit does not require a full Workers audit.
