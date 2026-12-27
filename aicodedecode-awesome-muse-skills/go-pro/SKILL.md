# Go Pro

Adapted for this Muse from the original `go-pro` skill in `aicodedecode/awesome-muse-skills` (MIT, commit 814bd3c, installed 2026-12-27 at the user's request).

## When to use

- Use this skill when writing, reviewing or structuring Go programs and services, designing concurrency, or setting up Go testing and CI.

## Design rules

- Treat errors as values. Check them, wrap them with context using `fmt.Errorf("...: %w", err)`, and never ignore one without a comment explaining why.
- Keep interfaces small and defined by the consumer. Accept interfaces and return concrete structs. Avoid `any` in APIs when a concrete type or a constrained generic works.
- Thread `context.Context` as the first parameter through I/O and long-running work. Never store it in a struct. Set timeouts on outbound HTTP clients and respect cancellation in loops and workers.
- Bound concurrency with worker pools or `errgroup`. Every goroutine needs an exit path through context cancellation or a closed channel. Prefer channels for orchestration and `sync` primitives for shared state.
- Keep layout proportionate. A thin `cmd/<app>/main.go` with `internal/` packages suits most services. Flat is fine for small programs. Package names stay short and lowercase.
- Defer cleanup for close and unlock, inject dependencies instead of mutable package globals, and document exported symbols.
- Shut down gracefully. On SIGTERM or SIGINT, cancel the root context, stop accepting work, drain in-flight work with a timeout, then exit.

## Testing and tooling

- Write table-driven tests with subtests, and use `httptest` for handlers. Test error paths and cancellation, not only the happy path.
- Run `gofmt`, `go vet` and `go test ./...` before reporting Go work done. Add `go test -race ./...` for concurrent code and in CI.
- Run `govulncheck` for dependency vulnerabilities and treat its findings as real work, not a step that may silently fail.
- Benchmark hot paths before optimizing. A plain mutex is fast, and correctness comes before atomics or lock-free tricks.
- In review, check error wrapping, ignored errors, context plumbing, goroutine exit paths, copied locks, data races and unbounded fan-out against external services.
