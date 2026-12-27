# Three.js for the Web

Adapted for this Muse from the original `threejs-for-the-web` skill in `aicodedecode/awesome-muse-skills` (MIT, commit 814bd3c, installed 2026-12-27 at the user's request).

## When to use

- Use this skill when adding, debugging or optimizing Three.js or WebGL in a web product, including interactive rooms, product viewers, configurators, data visualization, maps, simulations and storytelling scenes.
- Use 3D when the user must rotate, explore, configure or understand space. State the job of the scene in one sentence before writing code. Skip 3D for decoration that CSS, SVG or a short video does cheaper.

## Architecture

- Keep scene code separate from UI code. A scene module owns the renderer, camera and render loop, and exposes a small API to the framework that owns buttons, panels and state.
- Run one delta-time render loop with the delta clamped so tab switches do not teleport animation. Render on demand for mostly static scenes.
- Handle resize through a container observer, update camera aspect and renderer size, and cap pixel ratio, lower on large canvases and weak GPUs.
- Dispose geometries, materials, textures, listeners and the renderer on unmount. Route changes leak GPU memory otherwise.
- Constrain orbit controls with distance, polar angle and pan limits so users cannot get lost inside the model. Enable damping and keep touch scrolling usable.

## Assets, lighting and materials

- Prefer binary glTF models with compressed geometry and textures. Keep hero assets in low single-digit megabytes, show honest loading progress and lazy-load what the first view does not need.
- Set texture color space correctly, with sRGB for color maps and linear for data maps. Verify model scale, origin and units in the source tool instead of hiding them behind magic scale factors.
- Start lighting from an environment map plus one directional light. Share materials, use tone mapping and correct output color space, and tune exposure before adding lights.
- Keep one shadow-casting light with tight bounds and a modest shadow map. Bake or simplify shadows on mobile.
- Reach for built-in materials before custom shaders. Keep shader uniforms as the API and test fragment cost on a weak GPU profile.
- Check every asset license and keep attribution with the project.

## Performance and accessibility

- Set a budget before building. Aim for under about 100 draw calls on mobile scenes, merge static geometry and use instancing for repeats.
- Measure with renderer info and frame time on a mid-range phone. Cut draw calls, pixel ratio, shadow cost and transparent overdraw in that order.
- Provide the same information as HTML for screen readers, keyboard-operable controls for every drag action, and a static poster fallback for weak GPUs, data saver and reduced-motion settings. A blank canvas is a bug.
- Respect `prefers-reduced-motion` by stopping idle rotation and camera flights. Use HTML overlays for crisp labels and hide labels that face away or collide.

## Debugging

- For a black scene, check color space, tone mapping, light intensity, camera near and far planes, camera position and model scale.
- For washed-out or dark scenes, check the environment map, texture color space and exposure.
- For jitter, clamp delta time, smooth pointer and scroll values, and stop controls fighting camera animation.
- For slowness, count draw calls and pixel ratio before anything else. For growth on navigation, look for missing disposal. For desktop-only success, check texture limits and WebGL context loss on the phone.
- Never invent coordinates, dimensions or data points for maps and visualizations. Plot verified data and say what is approximate.
