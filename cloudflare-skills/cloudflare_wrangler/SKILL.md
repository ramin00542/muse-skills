# Cloudflare Wrangler

Adapted for this Muse from the official `wrangler` skill in `cloudflare/skills` (Apache-2.0, commit 632f781, vetted and installed 2026-12-27). The upstream MCP server and skill-feedback posting flow are deliberately not included.

## When to use

- Existing projects with `wrangler.jsonc`, `wrangler.json` or `wrangler.toml`, or when the user explicitly asks for Wrangler: local development, Previews, deployment, bindings, secrets and resource management.
- Cloudflare's `cf` CLI 1.0 is upstream's recommended default for new projects; do not add Wrangler to a new project, and run any `cf migrate` only with the user's approval.

## Inspect first

- Find the package manager, installed Wrangler version, package scripts, framework and the config the build/deploy command actually uses. Run commands through the project's scripts or package manager so its local version is used; do not silently upgrade Wrangler to match current docs.
- Establish the target account, Worker, environment and resource before any command that changes them. For data operations, determine whether the target is local or remote.
- CLI flags and config fields change: check project-local `wrangler --help`, `wrangler <command> --help` and the installed `wrangler/config-schema.json`, and fetch the relevant page from developers.cloudflare.com before writing commands or configuration. Do not rely on memorized examples; if retrieval is unavailable, state the gap instead of inventing syntax.

## Apply changes safely

- Prefer `wrangler.jsonc` for new config. Set a new project's compatibility date to today; review runtime changes and test when advancing an existing project's date. Preserve existing conventions.
- Check environment inheritance before adding bindings or variables; some fields must be set per environment. With the Cloudflare Vite plugin, the environment is chosen at dev/build time (`CLOUDFLARE_ENV`), not at deploy time.
- Reconcile dashboard changes with config before deploying: Wrangler can overwrite dashboard variables and routes, and omitted resource identifiers can trigger automatic provisioning.
- Distinguish local simulation from remote bindings; a locally running Worker can still touch real resources.
- Before a remote command, identify the authenticated member or API token and the narrowest role/scope the operation needs. Never ask the user to paste a token value into chat.
- Keep secret values out of command arguments, source code and logs; use interactive input or a protected file/stdin mechanism. Local secret files must be git-ignored and are not automatically uploaded. `wrangler secret put`/`delete` create and deploy a version immediately; use the `wrangler versions secret` workflow when a change must be staged.
- Before a rollback, check its limitations: connected resources and their data are not rolled back with Worker code.

## Previews

- Workers Previews needs project-local Wrangler 4.135.0 or later; make any required upgrade explicit.
- Use Previews for branch/PR environments under the same Worker, Version URLs for a specific uploaded version, and Wrangler environments for persistent separate Workers. Do not infer resource isolation from the Preview name; check the current configuration and resource-isolation docs before deploying, and never allow writes to production resources unless the user explicitly intends sharing.
- Preview URLs are public unless access controls are configured; tell the user and let them decide.
- When targeting a Wrangler environment, pass the same `--env` to every Preview command.

## Validate

- After config/binding changes in TypeScript, regenerate types with the project's `wrangler types`; run the relevant typecheck/tests.
- For deployment changes, use the project's build workflow and `wrangler deploy --dry-run` where supported. A dry run checks build and packaging only; it does not prove remote resources or runtime behavior.
- Report what changed, the target environment, checks performed and unresolved validation gaps.
