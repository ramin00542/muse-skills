# Professional Android Craft

User-approved professional development rules (2026-12-31). Applies to the box-making app and all coding work. Works alongside `no_heavy_files`, `green_first_release` and `live_visual_verification`.

## Before code

- Design before code: for a big change, first write down what changes, the decision and why, the data migration, and the edge cases. Do not re-guess a recorded decision later.
- Error, empty, offline, corrupt-data and boundary-amount states are designed from the start, not after a user complaint.

## Architecture

- Real modular architecture: presentation, logic (domain) and data layers separate; each module one responsibility.
- Small files and small functions, clear names. Money and balance logic never lives inside a screen or a button; it sits in domain/use-case code that can be unit-tested.
- No dead code, no magic numbers without a named constant, no copy-pasted blocks that should be one component.

## Changes

- Small, reversible changes with clear commits. A big change is split into steps so a bad step can be rolled back fast.
- Refactor first, behaviour change second, cleanup last — never all three in one step.

## Tests and release

- Tests before delivery: unit tests for money/balance logic and boundary amounts, database and migration tests with realistic data, UI tests for the main paths.
- A red build means no delivery. Never announce a version ready until the build is green and the release is actually published.
- Review the code before release: correctness, security, naming, dead code, effect on other sections. Formatting and style are checked automatically, not by taste.
- Rules are enforced in the build itself — file size, module boundaries, formatting — not only written in a document. A rule the build cannot check will eventually be broken.

## Security and data

- No secrets, keys or passwords in code or repo history.
- User data gets the least access it needs; backup and restore are tested, not assumed.
- Database changes never wipe existing user data; migrations are non-destructive and tested from every shipped version.

## Performance and docs

- Performance is judged on a real phone with a release build, not by guess and not only on an emulator.
- Living docs: README, module map, data model and decision reasons are updated with the code, in the same change — not afterwards.
- When delivering, report what was tested, what was not, and the line counts of the largest files touched.
