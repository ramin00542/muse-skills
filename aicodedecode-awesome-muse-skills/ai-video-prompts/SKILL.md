---
name: ai-video-prompts
description: Craft and adapt prompts for AI video generation and code-driven animation (motion graphics, explainer visuals, 3D scenes, interactive pieces) using proven prompt technique. Use when a video-gen or animation prompt must work first time; image prompts belong to ai-image-prompting.
---
# AI Video Prompts
Source: adapted from aicodedecode/awesome-muse-skills (MIT), reviewed 2026-12-28. Part of the Creator Video Stack. The upstream prompt corpus (545 creator prompts) was not copied; only the method is kept.
- Two genres: code-driven animation (prompt asks for HTML/Canvas/SVG/Three.js/GSAP/shader code) and video-gen direction (the prompt is the shot list for Veo/Sora-style models). Decide which before writing.
- Adapt technique, not wording: how a proven prompt describes motion, timing, camera, layers and loop structure transfers across models; literal text does not. A Veo shot phrase ("slow dolly-in, 35mm") works elsewhere; canvas easing language works in any code model.
- Video-gen prompt anatomy: subject and action, shot size and camera move, lighting and mood, timing beats, aspect ratio and duration, what stays still. One continuous action per clip; choreograph entrances and exits.
- Code-animation prompt anatomy: scene and layout, animation timeline with easing, interaction, performance budget for phone, reduced-motion fallback, exact text content (Persian RTL checked in the render).
- Partial or second-hand prompts are inspiration, not recipes. Credit the creator when publishing something visibly derived from their shared prompt.
- Always check the render: inspect frames per beat (or per second) before calling a video done; catch overlaps, cut-off words and broken RTL.
- License traps: check each tool/skill licence before client or commercial work; some video skills are noncommercial or AGPL, Remotion is free only for individuals/small teams.
- "Viral" examples are survivorship bias: use them for craft, never as a guarantee or invented metric.
