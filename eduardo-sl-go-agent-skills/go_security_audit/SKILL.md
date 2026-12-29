# Go Security Audit

Adapted for this Muse from `go-security-audit` in `eduardo-sl/go-agent-skills` (MIT, commit e25b517, installed 2026-12-28 after a full read; the upstream skill is read-only and ships no scripts). For dependency CVEs use `go_dependency_audit`; for writing Go use `go_pro`.

## When to use

- Security-reviewing a Go application or diff: input validation, SQL/command injection, SSRF, path traversal, auth, secrets, crypto, TLS, CSRF/cookies, logging hygiene.

## How to audit

- Pick the mode: targeted check (one concern), diff audit (changed lines), or full audit (default for "security review the service"). For codebases beyond ~20 files, locate the attack surface first (handlers, CLI entry points, queue consumers, anything parsing external input), then run one pass per concern: (a) input validation and injection, (b) auth, (c) secrets and crypto, (d) TLS, headers and rate limiting, (e) logging hygiene. Independent passes can go to parallel sub-agents.
- Run scanners first and fold their output in, noting any that are not installed: `govulncheck ./...`, `gosec ./...`, `go vet ./...`. Scanners find known patterns; the manual passes find logic flaws.
- Research before reporting: trace each suspicious sink back to an entry point — a sink fed only by constants is not a vulnerability — and check what upstream already enforces. Severity: BLOCKER (exploitable today by whoever controls the input), WARNING (needs a second failure or a privileged caller), SUGGESTION (hardening). Every finding states `file.go:line`, the entry-to-sink path, a one-sentence exploit, and the fix. Sort the report by severity.

## Checks

- **Input validation:** cap bodies with `http.MaxBytesReader`; decode into a typed struct, then validate — a successful decode is not a valid value. Reject rather than repair, and reply with the status, not internal error text. Reject non-http/https URL schemes.
- **Injection:** SQL always parameterized; dynamic filters append placeholders, never values; table/column names allowlisted. Commands via `exec.CommandContext(ctx, "tool", "--", arg)` with no shell, and input never selects the binary. Server-side fetches of caller URLs (SSRF) go through a client whose dialer rejects loopback, private, link-local and metadata addresses after DNS resolution, proxies disabled. User-influenced paths under `os.Root` (Go 1.24+); `filepath.Join` + `HasPrefix` misses symlinks. Archives: reject non-local entry names, cap entry count and bytes read. `html/template` only; `template.HTML(input)` disables escaping. Redirects same-site or allowlisted hosts.
- **Auth:** bcrypt or argon2id for passwords, compared with the library's constant-time compare; never plaintext, MD5 or SHA. Validate JWT signature algorithm, `exp`, `iss`, `aud`; reject `alg: none`; never hardcode the signing key. Authorize per request and check ownership, not only role — a valid token for user A must not read user B's row.
- **Secrets:** never hardcoded, committed (even in tests), or logged. Environment or a secrets manager; `.env`, `*.pem`, `*.key`, `credentials.json` gitignored; `gitleaks detect` in CI.
- **Crypto:** `crypto/rand` for anything unguessable (`rand.Text`, Go 1.24+); `math/rand` never. Constant-time secret comparison. AES-GCM with random nonce; no ECB, no unauthenticated modes. SHA-256/SHA-3 for integrity, HMAC for authentication, HKDF for key derivation, Ed25519 for signatures.
- **Transport:** `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, CSP, HSTS. TLS `MinVersion` 1.2 or 1.3, default cipher suites, never `InsecureSkipVerify` outside tests. Rate-limit auth, public and expensive endpoints per client. Session cookies `Secure`, `HttpOnly`, `SameSite`, `__Host-` prefix; no state change on GET; CORS from an exact-origin allowlist, never `*` on authenticated APIs. pprof only on an internal listener.
- **Logging:** log the identifier, never the credential. Whole-struct `%v` logging leaks whatever field is added next sprint; use structured fields.
