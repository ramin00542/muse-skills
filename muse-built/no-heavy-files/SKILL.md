# No Heavy Files

User rule (2026-12-31): no code file may be heavy. Applies to the box-making app and all coding work.

## Rules

- Never create or grow a heavy code file. A screen or module is split into small single-responsibility files: cards, forms, dialogs, sheets and logic each in their own file.
- Before adding a feature to an existing file, check its size first. If the file is already large, put the new code in a new file instead of appending.
- If a file passes roughly 500 lines, plan to split it. Splitting must not change behaviour, appearance or data; it is a pure refactor with the same tests passing.
- Modular architecture alone is not enough: a thousand-line screen inside a module is still a heavy file.
- When delivering code work, report the line counts of the largest files touched, so growth is visible before it becomes a problem.
- Prefer extracting the biggest self-contained block first (a card, a dialog, a payment section) over rewriting the whole file at once.
