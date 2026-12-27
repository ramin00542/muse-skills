# GitHub Actions Pro

Adapted for this Muse from the original `github-actions-pro` skill in `aicodedecode/awesome-muse-skills` (MIT, commit 814bd3c, installed 2026-12-27 at the user's request).

## When to use

- Use this skill when setting up, securing, speeding up or debugging GitHub Actions workflows, scheduled jobs, reusable workflows or deployments from Actions.

## Design rules

- Design triggers deliberately. Know the trust difference between `pull_request`, `pull_request_target`, `push`, `workflow_dispatch` and `schedule` before choosing one. Treat `pull_request_target` with a checkout of pull request code as privileged code execution.
- Set `permissions:` explicitly, starting from `contents: read` and elevating only the job that needs more. Prefer OIDC federation to clouds over long-lived stored keys.
- Pin third-party actions by full commit SHA and keep them current with Dependabot. First-party and own reusable workflows still get reviewed before their ref changes.
- Never interpolate untrusted event text such as issue or pull request titles into `run:` scripts. Pass it through environment variables instead.
- Cache dependencies keyed on lockfiles with restore keys. Do not let untrusted pull requests write caches that privileged workflows later read.
- Add a `concurrency` group that cancels superseded runs for pull requests and branch pushes. For data-collection jobs, guard against overlapping runs instead of cancelling a run that is publishing.
- Use matrices for version and platform coverage, fail fast on lint, and keep artifacts for job handoff rather than long-term storage.
- Gate production deployments with environments, required reviewers and branch policies. Separate building an immutable artifact from deploying it.
- Treat self-hosted runners as persistent machines running repository code. Isolate them, make them ephemeral where possible, and never expose them to fork pull requests on public repositories.

## Scheduled workflows

- Do not promise exact timing from the `schedule` event. Scheduled runs can be delayed for hours or dropped under load, especially at busy minutes such as the top of the hour.
- Offset cron minutes away from busy boundaries as a backup, and verify actual run times in Actions instead of trusting the cron expression.
- When freshness matters, trigger `workflow_dispatch` from an external scheduler through the GitHub API, skip dispatch when a run is already active or the last success is fresh, and add a watchdog that checks data age. See the `cron_monitoring` and `cloudflare_pro` skills.
- Keep any token used for dispatch fine-grained, limited to the one repository and the Actions permission, and stored only as a secret in the scheduler. Never put it in workflow YAML, code or chat.

## Verify

- Read the workflow file as it exists on the branch that will run it. A merged pull request does not prove a workflow file changed, and some integrations cannot write under `.github/workflows/`.
- After a change, check the next real runs in Actions for trigger type, timing, conclusion and published output. Report the observed runs, not the intended schedule.
- Watch run duration, queue time, cache hit rate and minutes spend when optimizing. Measure before adding matrices or self-hosted runners.
