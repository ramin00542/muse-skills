# Cron Monitoring

Adapted for this Muse from the original `cron-monitoring` skill in `aicodedecode/awesome-muse-skills` (MIT, commit 814bd3c, installed 2026-12-27 at the user's request).

## When to use

- Use this skill when adding monitoring to scheduled jobs, detecting missed or late runs, or checking that recurring automation and data pipelines stay fresh.

## Core pattern

- Monitor absence, not only failure. Exit-code alerts catch a job that ran and failed. Only a heartbeat or dead man's switch catches a job that never ran because the scheduler died, credentials expired or a deploy broke the trigger.
- Track three signals per job. It started on time, it completed successfully, and its duration stayed within normal bounds. A sudden duration jump often precedes outright failure.
- Separate the start signal from the success signal. No start points at the scheduler or trigger. A start without success points at the job itself. They need different fixes.
- Set the expected window from observed history, with a grace period wide enough for scheduler jitter and variable duration. Too tight creates false alarms that teach everyone to ignore alerts. Too loose delays detection.
- Keep a registry of every scheduled job with its schedule, owner, last successful run and what breaks if it silently stops. Alert on jobs with no monitoring configured.

## Freshness monitoring

- For data pipelines, monitor the age of the published output as well as the job. Fresh output is the outcome the user cares about, and it catches failures in every upstream step at once.
- Define a staleness threshold from the promised interval plus realistic run time, then check it on an independent schedule. A watchdog that shares the failing trigger is not independent.
- When output goes stale, trigger recovery once if that is authorized, then report what was observed, what recovery was attempted and what still needs the user. Do not retry in a loop against rate limits or blocks.
- Route alerts to a place the owner actually reads, with the job name, last success time, expected interval and the next diagnostic step.

## Verify

- Test the alert path by simulating a missed run on a non-critical job or a test heartbeat. Untested monitoring is decoration.
- Keep heartbeat pings simple and fire-and-forget so a monitoring outage does not fail every job. Monitor the monitor separately.
- Review duration trends and alert history periodically. Tune grace periods from evidence instead of widening them after every false alarm.
