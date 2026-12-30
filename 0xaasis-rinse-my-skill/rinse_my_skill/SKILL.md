# Rinse My Skill (skill safety scanner)

Adapted for this Muse from `0xaasis/rinse-my-skill` (MIT, commit c656a86,
installed 2026-12-31 after a full read of the bundled script). The bundled
script is `scripts/rinsemyskill.py`, Python 3 standard library only, no
network, no subprocess, no code execution of the scanned skill.

## When to use

- Before installing any third-party agent skill, scan the candidate folder
  as one input to vetting, alongside reading its full SKILL.md and every
  script it runs.
- When comparing a skill update against the installed version, to list new
  risky lines the update introduced.

## Commands

- Report only (default): `python3 ~/workspace/custom-skills/rinse_my_skill/scripts/rinsemyskill.py <skill-folder> --simulate`
- Machine-readable: add `--json`.
- Update check: `python3 ~/workspace/custom-skills/rinse_my_skill/scripts/rinsemyskill.py <new-folder> --compare <old-folder> --fail-on-new-risk`

## Safety rules for this Muse

- A clean score never proves a skill is safe, and a flagged line is not
  proof of malice. The scanner is a shortlist for human reading; the full
  manual read and the registry security rules still decide installation.
- Report-only by default. Do not use `--clean`, `--patch`, `--manifest`,
  `--html` or `--trace` unless the user explicitly asks for that output,
  and never install a cleaned copy without re-reading it in full.
- Scan only candidate skill folders. Never point it at the home directory,
  credential stores, or folders containing real secrets; findings quote
  the flagged lines (secret-looking values are redacted, but do not rely
  on that).
- Never run the scanned skill's own installer or scripts as part of a scan.
