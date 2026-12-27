# Lieflat Less AI Tone

Adapted for this Muse from `larashero3-dotcom/lieflat-less-ai-tone` (CC BY-NC 4.0, commit fe77df0, installed 2026-12-27 at the user's request). Attribution stays with the upstream author. The license is non-commercial, so do not use this skill for paid client writing or product integration without a separate license from the author.

## When to use

- Use this skill only for a finished Chinese draft the user wants checked for AI-writing tone. It is a post-draft editing pass, not a drafting tool.
- Do not apply its Chinese prose rules to Persian, English or other languages, and never use its signals to claim a text was or was not written by AI or to identify an author or model.
- For Persian or English tone work, say this skill does not cover that language and offer a normal edit instead.

## Workflow

- Run the local detector on the draft file with `python3 ~/workspace/custom-skills/lieflat_less_ai_tone/scripts/detect.py <file> --json`. The scripts are local only and make no network requests.
- Extract semantic candidates with `python3 ~/workspace/custom-skills/lieflat_less_ai_tone/scripts/detect.py <file> --candidates` and judge them against `references/semantic-criteria.md`. Use `references/DETECT.upstream.md` for how detection grades are defined.
- Report before editing. Show the counts or rates, the research evidence behind each rule, the exact passages from the draft, the proposed edits, and the passages you would leave alone with the reason.
- Wait for the user's reply. Do not rewrite the draft before they accept the proposal or adjust its scope.
- After approval, make the smallest accepted changes, preserve facts, numbers and qualifications, then run the detector again and show a before-and-after report. Offer an HTML side-by-side view only when the user wants one.
- Keep the user's own style. A single local hit is a local observation, not proof about the whole text, and the upstream research figures describe its samples rather than a universal detector.
