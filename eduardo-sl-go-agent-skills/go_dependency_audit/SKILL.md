# Go Dependency Audit

Adapted for this Muse from `go-dependency-audit` in `eduardo-sl/go-agent-skills` (MIT, commit e25b517, installed 2026-12-28 after a full read; the upstream skill is read-only and ships no scripts). The other 33 skills in that repo largely overlap `go_pro` and stay in the registry as candidates.

## When to use

- Auditing a Go project's dependencies, checking for CVEs, cleaning up `go.mod`, upgrading modules, or evaluating a third-party package before adding it. For code-level security use `go_security_audit`; for writing Go use `go_pro`.

## Vulnerability scanning

- Run `govulncheck ./...` — it reports only vulnerabilities reachable from your code paths, not every transitive dep. Pin it as a module tool (Go 1.24+: `go get -tool golang.org/x/vuln/cmd/govulncheck`, then `go tool govulncheck ./...`) so local and CI runs match; it can also scan a built binary with `-mode=binary`.
- It belongs in CI with no silent-failure mode: a finding is real work, not a warning to swallow.
- Optional extras when already available: `trivy fs --scanners vuln .` for containers plus deps.

## go.mod hygiene

- `go mod tidy` before every commit; in CI, `go mod tidy && git diff --exit-code go.mod go.sum` catches stale deps.
- No committed `replace => ../local-path` — it breaks every other checkout; local multi-module work belongs in `go.work`. The only exception is a temporary fork with a linked issue.
- `go mod verify` confirms downloaded modules match their checksums; a failure means possible supply-chain tampering.

## Evaluating a new dependency

- Ask first: a new module is code the project must audit, update and trust indefinitely, so never add one silently. Name the standard-library alternative and why it is not enough (since Go 1.21, `slog`, `slices`/`maps`, `errors.Join`, ServeMux routing and `os.Root` removed many reasons to add one). If stdlib solves it in under ~100 lines, write it.
- Check: maintenance (recent commits, answered issues), license compatibility, transitive size (`go mod graph` after a trial `go get`), API stability (v1+, semver discipline), and whether it has meaningful tests. Stars alone mean nothing.
- Avoid frameworks that take over `main`, ORMs that hide the SQL, and code generators nobody understands.

## Version audit and upgrades

- `go list -m all` lists everything; `go list -m -u all` shows available updates. `go mod why <module>` explains a transitive dep; `go mod graph` shows the tree.
- Watch for: transitive deps with known CVEs, abandoned transitives (no commits in 2+ years), a dep forcing a higher minimum version on everyone, two major versions of one library linked side by side, and oversized transitive trees.
- `go get -u` never crosses a major version — `foo/bar/v2` is a different module path, so a major upgrade is a migration with import-path changes and a changelog read. After any update: `go mod tidy`, then the full test suite with `-race`.
- Minimal version selection builds with the highest minimum any module requires, so adding one dependency can raise another's version. Application fixes are `replace` (temporary fork, issue linked) and `exclude` (known-broken version); `retract` is the library-side signal for versions published by mistake. Developer tools are `go.mod` tool dependencies, not a `tools.go` file.

## Report format

State module, Go version, direct/indirect counts, then findings by severity: vulnerabilities with the fixed version, outdated deps with available versions, and clean observations (no `replace`, actively maintained, checksums verified).
