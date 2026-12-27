# Muse Video Prompt

Adapted for this Muse from `masonmosen/muse-video-prompt-skill` (MIT, commit fa97259, installed 2026-12-27 at the user's request). Author-specific defaults from upstream, such as reply language and dialogue accent, were removed. Reply in the user's language and use the dialogue language the user asks for.

## When to use

- Use this skill when the user wants a video from Muse built-in video generation, a longer video stitched from segments, or a check of whether a generated clip followed its prompt.
- Read `~/docs/media.md` for the current video model, duration limits and availability before promising a length or feature. Upstream measurements age quickly, so treat the numbers in `references/model-notes.md` as a starting point to re-verify.

## Workflow

- Write the prompt with the six-part template in `references/prompt-template.md`. State the target duration and aspect ratio in the prompt, describe the character precisely, and time the beats across the full stated duration.
- Show the user the prompt you wrote and generate only after they approve it. Pass an approved prompt to the video tool unchanged instead of silently expanding it.
- Prefer text-only generation. When a reference image is needed, confirm the file exists and use an ASCII file name.
- Split only work longer than one generation allows. Give each segment its own prompt, repeat the character description word for word across segments, chain segments with the previous segment's snapshot when the tool supports it, and stitch with `ffmpeg` following `references/stitch-workflow.md`.
- Say plainly before generating that face identity across segments is not guaranteed. See `references/consistency.md` for tactics that help and their limits.
- Verify every segment before delivery. Extract frames with `python3 ~/workspace/custom-skills/muse_video_prompt/bin/extract_frames.py <video> [count] [out_prefix]`, which only calls local `ffprobe` and `ffmpeg`, then look at the frames and report what matched the prompt and what drifted. Check the real duration with `ffprobe` instead of trusting the requested length.
- Name what you cannot verify, such as audio quality, lip sync and motion smoothness, and leave that final check to the user. Never invent frame or sound details you did not inspect.
- Deliver the final video file, keep the segment files for a stitched piece, and summarize the frame-check findings with the delivery.
