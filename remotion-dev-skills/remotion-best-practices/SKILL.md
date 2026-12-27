# Remotion Best Practices

Installed 2026-12-27 at the user's request from the official `remotion-dev/skills` repository (commit 2d81424). This is the upstream umbrella skill that routes to all other Remotion skills. Their reference files are kept under `references/upstream/`, so read the matching file there instead of relying on general React habits, which break Remotion in specific ways.

## Routing

- Creating a new video, composition or project, read `references/upstream/remotion-create/REFERENCE.md`.
- Writing or editing Remotion React markup, animation, timing, audio, fonts, images, transitions or effects, read `references/upstream/remotion-markup/REFERENCE.md` and the topic file it points to.
- Captions and subtitles, read `references/upstream/remotion-captions/REFERENCE.md`.
- Maps and geographic explainers, read `references/upstream/remotion-maps/REFERENCE.md`.
- Reusable Elements from element libraries, read `references/upstream/remotion-elements/REFERENCE.md`.
- Studio preview and timeline markers, read `references/upstream/remotion-studio/REFERENCE.md`.
- Rendering a video or still, read `references/upstream/remotion-render/REFERENCE.md`.
- Media metadata and trimming helpers, read `references/upstream/remotion-multimedia/REFERENCE.md`.
- Editable markup and interactivity, read `references/upstream/remotion-interactivity/REFERENCE.md`.
- SaaS and Player embedding, read `references/upstream/remotion-saas/REFERENCE.md`.
- Upgrading Remotion, read `references/upstream/remotion-upgrade/REFERENCE.md`.
- Looking up Remotion documentation, read `references/upstream/remotion-docs/REFERENCE.md`.
- License questions, read `references/upstream/remotion-license/REFERENCE.md` and check the current terms before commercial use. Remotion has its own license, separate from these skill files.

## Working rules

- Change only the project files the user's request covers. Explain required dependency or configuration changes before applying them, and leave agent settings, plugins and installed skills alone.
- Preserve the user's own edits. If a file changed unexpectedly, do not overwrite it without asking.
- Scaffold a new project only where the user wants it, and say which command will run before running package installers such as `npx create-video`. Those download code and dependencies.
- Preview in Remotion Studio when the project runs, and verify the composition actually loads before reporting it works.
- Render only the compositions, formats and lengths the user asked for. Check the rendered file's duration and dimensions before delivery, and deliver the file itself with the report.
- For Persian or Arabic text in a composition, read `references/upstream/remotion-markup/arabic-text.md` before writing the markup.
