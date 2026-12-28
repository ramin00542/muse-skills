---
name: realistic-game-graphics
description: Make a 3D game look realistic step by step with named graphics techniques covering procedural textures, normal and roughness maps, ambient occlusion, HDRI sky and environment lighting, soft shadows, detailed meshes, clear coat paint, reflections, subsurface scattering, particles, volumetric fog and light, motion blur, emissive bloom, ACES tone mapping and colour grading. Use when building or improving a game, especially racing and driving games, or when the user asks to make game graphics more realistic.
---

# Realistic Game Graphics

Source: adapted and expanded from a 12-step Persian Instagram reel by mrbisto1 (Mr.21), 2026-12-27: https://www.instagram.com/reel/DhctnpJR77e/

Core idea: never ask an AI or a teammate to just "make it more realistic". Name one specific graphics technique at a time, apply only that change, look at the result, check performance, then move to the next step. Vague realism requests produce random changes that are hard to judge or undo.

## Ground rules

- Work one step at a time, in the order below. Materials first, then lighting, then the hero object, then atmosphere and post-processing last.
- Take a screenshot from the same camera before and after every step, and note the frame rate on the target device. A step that looks good but halves the frame rate is not finished.
- Keep every step reversible: separate material, light or post-processing setting per step, so a bad step can be dialled back without losing the earlier ones.
- Match the budget to the platform. Planar reflections, volumetric fog and full-screen motion blur are expensive on phones. On mobile, prefer baked ambient occlusion, blob or low-resolution shadows, fake reflections with environment maps, and distance fog.
- Tune intensity down after adding an effect. Most amateur-looking results come from every effect at full strength at once.

## The 12 steps

1. Procedural noise for ground (آسفالت واقعی): break up flat road and terrain colours with procedural noise so asphalt, dirt and concrete stop looking like coloured plastic. Vary noise scale per surface and keep lane markings readable.
2. Normal mapping for detail (ترک صخره‌ها): add normal maps to rocks, walls and road edges so cracks and bumps catch the light without extra geometry. Check the light direction makes the detail read as depth, not as noise.
3. Roughness maps for wet and dry (خیس و خشک جاده): use a roughness map so puddles and wet patches are smooth and reflective while dry asphalt stays rough and matte. This contrast sells realism more than raising overall shininess.
4. Ambient occlusion (گوشه‌های تیره): darken corners, crevices and the contact area under cars and objects. Without it, objects look pasted onto the scene. Bake it where possible; screen-space AO is the costly option.
5. Low sun and soft shadows (سایه‌ی غروب): use one clear directional light, low like sunset when the scene calls for it, with soft shadow edges. Long shadows add depth; keep shadow resolution and distance tuned so they do not shimmer.
6. Detailed hero mesh (ماشین واقعی): replace placeholder boxes with a proper detailed model of the hero object, for example a real car mesh instead of a box car. Spend polygons on the silhouette and the parts the camera sees most, and use lower-detail versions at distance.
7. Clear coat paint (برق رنگ): give car paint a clear coat layer over the base colour so highlights sit on top of the colour like real lacquer. Keep the base colour slightly desaturated so the coat does the shining.
8. Reflections (بازتاب): let wet roads and glossy surfaces mirror the car and lights. Planar reflections look best on flat wet ground and cost the most; environment-map or screen-space reflections are the cheaper fallback.
9. Volumetric fog and light rays (مه): add fog with depth around mountains, trees and buildings, plus sun rays where light breaks through. Fog should separate distance layers, not wash out the road ahead of the player.
10. Motion blur for speed (حس سرعت): blur the background and road edges with camera or per-object motion blur while keeping the player car sharp. If the player object blurs too, the game feels broken instead of fast.
11. Emissive parts and bloom (شعله‌ی نیترو): make nitro flames, headlights, taillights and neon emissive, then add restrained bloom so they glow. Bloom threshold matters: only truly bright things should glow, not the whole scene.
12. ACES filmic tone mapping (رنگ سینمایی): finish with ACES filmic tone mapping and one final colour pass to balance light, contrast and saturation across everything added above. Do this last, because it changes how every earlier step looks.

## Prompt pattern for AI coding agents

Give one instruction per message, in this shape:

- Name the technique, the surface or object, and the goal: for example, add a roughness map to the road so wet patches reflect light while dry asphalt stays matte.
- Say what must not change: gameplay, controls, camera, layout and existing materials stay as they are.
- Ask for a screenshot or a short run after the change, plus the frame rate, before accepting the step.
- If a step looks wrong, adjust its intensity or scale first. Do not stack the next effect on top of a broken one.

## Engine notes

- Unity: URP covers most steps with Lit materials, normal and roughness maps, SSAO, soft shadows, fog and post-processing volumes with bloom, motion blur and ACES tone mapping. Clear coat and planar reflections are stronger in HDRP.
- Unreal: the same steps map to material normal and roughness inputs, DFAO or SSAO, directional light shadows, clear coat shading model, planar reflection actors, volumetric fog, motion blur and filmic tone mapping.
- Godot: use StandardMaterial3D normal and roughness maps, SSAO and soft shadows in project settings, fog, glow for bloom, and tonemapping in the environment. Watch mobile performance closely.
- Three.js and WebGL: MeshStandardMaterial or MeshPhysicalMaterial gives normal maps, roughness maps and clear coat. Add fog, shadows, environment lighting and post-processing passes for bloom and motion blur, and set ACES filmic tone mapping on the renderer.

## Verify before calling it done

- Compare the first and last screenshots from the same camera. The scene should read as one coherent place, not twelve effects competing.
- Play it, do not just look at it. Check that fog, blur and reflections never hide the road, obstacles or UI.
- Check frame rate on the weakest target device, and keep a quality setting that turns off the expensive steps first: planar reflections, volumetric fog, motion blur, then screen-space AO.
- Report which steps were applied, which were skipped for performance, and the before and after frame rate.

## Lessons from the sample build

Learned building «جاده‌ی غروب خیس» (Wet Sunset Road), a playable browser sample with a blue Peykan on a wet mountain road at sunset, 2026-12-27:

- Give every one of the 12 steps its own toggle in a graphics panel. Seeing a step switch off and on, for example the detailed car mesh collapsing back to a plain box, teaches more than any description and makes before and after checks trivial.
- Add automatic quality scaling: when frame rate drops, reduce the expensive effects first and cap pixel ratio, so a mid-range phone stays smooth without the player touching settings.
- Design touch controls first for phone play: large steering, gas, brake and nitro targets that fit the phone width without covering the road, plus keyboard controls for desktop.
- Keep the HUD readable at phone size and in the player's language: speedometer with a large readable number, distance, score and checkpoint timer, right-to-left layout for Persian.
- Gameplay sells the graphics: checkpoints with a timer, traffic and cones to dodge, collision slowdown and a restart loop give the player a reason to drive through the scene instead of just looking at it.
- Automated checks can start the game, open panels and flip toggles, but they cannot hold the gas pedal. Sustained driving, collisions at speed, nitro feel and frame rate on the real phone still need a human play test. Say which parts were actually driven and which only passed code and screenshot checks.

## Second reference set: snow rally notes

Adapted from a snow rally reel by holcdenis, 2026-12-26: https://www.instagram.com/reel/DhbFapateJF/ The same core idea in a different scene: flat white ground and cone trees become a believable winter race when each missing technique is named and switched on one at a time, ideally while driving so the change is visible in motion. Techniques this set adds or sharpens:

- HDRI sky and environment lighting (آسمان و نور محیطی): when materials look right but the light still feels wrong, the sky is usually the problem. An HDRI sky or environment map brings in the time of day, sky colour and reflections together, so paint, ice and wet surfaces pick up the same evening light. Keep a low-resolution environment map on mobile.
- Subsurface scattering (درخشش برف): light enters snow, ice, skin, wax and leaves and glows from inside instead of bouncing straight off. Use it for snowfields, ice and translucent materials. The cheap fallback is a soft wrap-lighting or emissive tint on the shadow side.
- Particles tied to motion (ذرات): snow spray off every wheel, dust behind tyres, rain, sparks and exhaust sell speed and surface contact. Spawn rate and direction must follow wheel speed and steering, or particles look like decoration. Cap particle counts hard on phones and reuse a pool instead of allocating.
- Volumetric light beams (نور چراغ‌ها): headlight beams, god rays through trees and light shafts in fog need visible volume, not just a bright spot on the ground. Fake beams with transparent cones are far cheaper than true volumetrics and usually enough at night or in snow.
- Colour grade as its own final step (رنگ سینمایی): after tone mapping, grade the whole image like film: lift shadows slightly, protect highlights, and push one dominant colour story, for example cold blue snow against warm evening light. Grade last, because it changes how every earlier step reads.
- Material contrast tells the story: ice shines and rubber does not, wet asphalt reflects and dry asphalt does not, snow glows and rock does not. Set roughness and scattering per material so neighbouring surfaces disagree with each other the way real ones do.
- Pressed-in detail: tire tracks, footprints and ruts belong in normal maps or decals following the path actually driven, so the world remembers the race. A track that appears behind the car sells weight better than a static texture.
- Scene dressing is part of realism: forest shadows falling across the road, a lake acting as a mirror beside it, and distant mountains in fog layer the scene into foreground, midground and background. Flat scenes usually lack layers, not polygons.

## Third reference set: web racing research, 2026-12-28

Researched for the «جاده‌ی غروب خیس» upgrade from web, GitHub and X examples (LibreCorsa, Apex Nitro, Neural Driver, TORQ, Drift World, SHUTO/EDENFALL). Ideas and techniques only, no copied code or assets:

- Sense of speed is layered, not a speed number: dynamic FOV that widens with speed and boost, a camera that pulls back and lags under acceleration, speed streaks kept to the screen edges, a few pixels of controlled shake, and blur only in the periphery and only while boosting. The player car stays sharp. Source: https://soyouwannagame.dev/watch/sense-of-speed?code=true
- Near-road optical flow is the first visual budget: asphalt grain, lane dashes, curbs, guardrail reflectors and posts close to the camera path sweeping past sell speed before any post-processing. Do not widen FOV to compensate for an empty scene. Source: https://github.com/huntergdavis/slamdemonium/blob/HEAD/docs/research/speed-and-vibe.md
- Speed-scaled steering and weight transfer: more lock at low speed for tight turns, tighter response at high speed for stability; brake dive, throttle squat and body roll in corners sell mass. A car that responds instantly feels twitchy and slow.
- Three connected risk loops make arcade racing addictive: drifting charges nitro, nitro raises top speed, and higher speed makes near misses worth more through a combo multiplier; a crash resets the combo. Drift needs a visible slip angle, tire smoke, skid marks and score, with counter-steer assist so it is catchable.
- Racing HUD pattern: prominent speedometer (big number plus arc or bar), nitro bar that glows when full, checkpoint timer top-centre, short centre-screen event messages (combo, near miss, checkpoint), large semi-transparent touch controls away from the road centre. Source: https://polyspawn.de/guides/roblox-racing-game-ui
- Mobile Three.js budget: cap pixel ratio near 1.5 on phones, InstancedMesh or shared geometry/materials for repeated trees, posts, signs and cones, no allocation inside the render loop, and automatic quality that cuts full-screen effects and shadows first, then restores quality gradually when frame time recovers. Sources: https://www.glitchless.gg/threejs-performance-optimization.html and https://dev.to/devlyo/your-threejs-demo-runs-at-60-fps-on-your-laptop-and-12-fps-on-a-phone-heres-why-2peh
- A live scene behind the start menu, a 3-2-1 countdown and difficulty choices make a sample feel like a game before the first corner; synthesized WebAudio engine, nitro, drift and checkpoint sounds (started only after user interaction, with a mute key) add feel without asset files.

## Fourth reference set: Persian snow rally, Pride on Chalus Road, 2026-12-28

Adapted from a Persian reel by arminsaneeii (Armin Saneei): https://www.instagram.com/reel/Dhdhe3wAQdF/ A white Saipa Pride drives a snowy Chalus Road scene while 12 named techniques are layered one at a time. The core list duplicates the first two reference sets (procedural noise, normal map, roughness map, ambient occlusion, HDRI sky, soft shadows, planar reflection, subsurface scattering, particles, volumetric light, motion blur, colour grade), so do not re-add those as new steps. What this reference adds is application detail:

- Localize the hero scene: a recognizable local car and road (Pride, Chalus Road) carry the realism demo further than a generic car on a generic track. For a Persian audience, local plates, signs, billboards and mountain/forest dressing are scene identity, not decoration.
- Pair each technique with one visible material contrast in the prompt: snow stops looking like white paper (procedural noise), tire tracks look carved in (normal map), ice shines and rubber does not (roughness map), tree bases sit in shadow (ambient occlusion). One technique, one surface, one visible before/after.
- Fix lighting after occlusion, not before: the reel calls out that the scene still looks wrong after AO, then adds HDRI sky for the sunset and soft shadows so the forest shadow falls across the road. Order matters; grading a badly lit scene only makes a cinematic bad scene.
- Reserve planar reflection for one hero flat surface: the frozen lake segment mirrors the car and mountains, then the drive leaves it. A short mirror segment sells more than a whole reflective world and keeps the mobile budget survivable.
- Add motion last: particles under every wheel and volumetric headlight beams come before motion blur, and motion blur is the step that finally sells speed. Colour grade closes the sequence.
- Treat the reel as a CGI showcase, not proof of a playable game: it is synthetic footage with a comment-for-prompts call to action, so frame rate, controls and collision are unverified. Copy the technique order, not the marketing claim.

## Game UI reference resources

Checked 2026-12-29 at the user's request:

- OpenGame Game UI Database: https://opengame.io/gui (catalogue repo: https://github.com/opengamehq/game-ui-database). A free, no-account reference library of 15,112 AI-generated interface screens in 1,574 complete sets (title, menu, HUD, inventory, map, settings, results), each set in the style of one released game, all 1920×1080, tagged by screen type, art style, genre, platform, era and point of view, with a six-second AI gameplay clip per set. Licence per the site: free to use as reference, mood boards, prompts and in shipped products; the pictures themselves may not be resold or repackaged as an asset pack or dataset.
- Use it as layout and style reference for menus and HUDs, not as ready assets: screens are flat AI pictures with no code, no components and no Persian or right-to-left text, and the 16:9 landscape framing must be redesigned for portrait phone play and large touch targets. Check AI text and numbers in any screen before copying a layout.
- Trademark caution: sets are original pictures inspired by named released games, not screenshots, and the site is not affiliated with those games. Borrow structure and readability, not a named game's identity, characters or branding.
- Do not install its MCP server or CLI, or paste its agent-setup prompt, without a separate security review and the user's explicit approval for that specific item; browsing the site needs no account or key.
