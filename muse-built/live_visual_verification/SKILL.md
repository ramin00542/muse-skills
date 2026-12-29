# Live Visual Verification

## Look at the rendered page, not the code

- Render or open the actual page and look at a screenshot before reporting any visual change as done. Passing tests, a merged change and correct-looking markup do not show what the user sees.

- Check at a phone width and a desktop width in the same pass, even when the request names only one of them. A fix applied to one size often leaves the other size with the old behavior, and the user then has to ask for the same fix twice.

- Judge the first screen at each size. The main content should be visible right away, and search, filters, sorting and other controls should stay compact instead of filling the screen before any content appears.

- Check every default state the user specified, such as sections, panels and filter groups starting closed and opening on click, at both sizes. Confirm the active selection stays visible on the closed control so the user is not lost after choosing.

## Check geometry and interaction, not just presence

- Inspect maps, charts, diagrams and generated artwork for correct shape, position, proportions and empty space, not only for whether they render. Distorted or misplaced regions usually mean the source paths or projection were transformed wrongly, so compare against the original asset before adjusting styles.

- Exercise the interactions the change claims to add, such as zoom, pan, reset, expand and collapse, and confirm each one visibly works. A control that exists but does nothing is a failed delivery.

- Compare the result against the user's screenshot or complaint point by point when they sent one. Name each reported problem and confirm it is gone in the rendered view, rather than reporting the change in general terms.

## Confirm the user can see the new version

- Open the live site or shared link the user will actually use and confirm it shows the new version before saying it is updated. A merged change that publishes on a later scheduled run or deploy is not live yet, so say when it will appear and what will prove it.

- Recheck the live page after that publish or deploy step when you can, and report what you saw there. When you cannot recheck, state plainly that the live result is still unverified instead of implying it was checked.

- Point the user at the exact spot to look at, such as the named button, section or count that should now appear, so they can confirm in seconds. Ask about the specific element when their judgment is still needed, not whether the whole design is liked.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Show the phone and desktop screenshots side by side when a layout choice is open, so the user decides from what they can see.

- Keep a short visual checklist from the user's past corrections for the same site and run it on every later change, so a fixed problem does not quietly return.
