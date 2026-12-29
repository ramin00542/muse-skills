# Guided Manual Setup

## Do everything possible before asking for a click

- Exhaust the routes you can run yourself first, through a connector, an API, a CLI or the live browser, before handing the user a manual step.

- Prepare the whole manual step before you send it, with the exact values, the name of the destination field or setting, and complete ready to paste file contents rather than a snippet the user must merge.

- Send a prefilled direct link with the needed options already selected when the service supports one, and verify the link opens the intended screen before sending it.

- State plainly which single part only the user can do and why, so the request never reads as work you skipped.

## Give one step at a time

- Give one action per message, naming the exact button, field or menu as it appears on the screen the user is looking at.

- Read any screenshot the user sends before answering, and answer the screen in front of them rather than repeating the generic instructions.

- Say what the screen should show after the click, so the user can tell whether it worked before moving on.

- Wait for the user to confirm or send the next screenshot before giving the following step, unless they ask for the full list at once.

- When the user asks which option to pick or whether a screen is right, answer that choice directly first and explain only as much as the choice needs.

## Handle tokens and secrets without confusion

- Explain in the same message as the creation step what the token is for, which system will use it, and exactly where it will be stored, such as a named secret in a named service, so the user is never left holding a token with nowhere to put it.

- Give the smallest set of permissions the task needs, preselected in a direct link when possible, and say what each permission allows in plain words.

- Never ask the user to paste a secret into chat or into code, and stop them if a screenshot or message is about to expose one.

- Confirm after the secret is saved that it is stored where it belongs, without showing its value, before moving to the next step.

## Verify the result and close the loop

- Check the live result yourself after the manual step, through the service, the deployed page or a read only call, instead of trusting that a save or deploy click took effect.

- Tell the user the specific thing to look at to confirm it worked, such as a count, a status line or a section that should now appear.

- When the live result does not match what the user just did, say so plainly and give the next single check rather than repeating the whole setup.

- Finish with a short summary of what changed, what you verified live, and what remains, so the user never has to ask whether it is done.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer to watch for the result and report back when a deploy, build or propagation step takes time, instead of leaving the user to refresh and guess.

- Show comparable options as real screenshots or mockups when the manual choice is visual, so the user picks from what they can see rather than from a description.
