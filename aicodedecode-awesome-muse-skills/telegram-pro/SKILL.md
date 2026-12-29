# Telegram Pro

Adapted for this Muse from the `telegram-pro` skill in `aicodedecode/awesome-muse-skills` (MIT, Copyright (c) 2026 Abhit Tomar; saved in `ramin00542/muse-skills` at commit ff12f863, upstream commit 7fc5de51, reviewed 2026-12-27, installed 2026-12-29). Text-only; no scripts installed.

## When to use

- Use for planning or drafting Telegram channel/group posts, broadcasts, bot workflows and group management, especially Persian news/AI groups. Pair with `persian_writing` for the copy itself and `news_batch_publish` for dated news batches.
- This skill does not by itself authorize sending, creating a bot, or using an account. Send only through a route the user approved, and never through a third-party relay or listener service without a separate explicit decision and full script review.

## Rules

- Channels broadcast one-way; groups discuss. For news, post 1-3 times per day at most, at a consistent cadence, with valuable content and pinned key messages.
- Bots cannot initiate contact. Keep bot tokens secret, rotate if exposed, and never ask for tokens in chat; use secure credential entry. Never paste a token into code, a post or a file.
- Group management: clear admin roles, pinned rules, slow mode and anti-spam where needed; enable two-step verification for admins.
- Format posts for forwarding: clear headline first, short bullets, official links at the end. For Persian posts, start lines with a Persian word so direction stays RTL, use ZWNJ and Persian punctuation, and keep Latin links/handles intact. No emoji unless the user or the channel's established style explicitly asks for it.
- Only official free offers (free tiers, trials, official credits); never leaked or shared API keys, and verify an offer on the official source before posting it.
- Verify a send actually landed before reporting it; distinguish prepared, sent, and confirmed-live as separate states.
