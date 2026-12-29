# News Batch Publish

Adapted for this Muse from the `news-batch-publish` skill in `aicodedecode/awesome-muse-skills` (MIT, Copyright (c) 2026 Abhit Tomar; saved in `ramin00542/muse-skills` at commit ff12f863, upstream commit 7fc5de51, reviewed 2026-12-27, installed 2026-12-29). Text-only; no scripts installed.

## When to use

- Use for assembling, checking and publishing a dated batch of news items (for example a Persian AI-news group or radar-jahan), and for correcting a published batch. Pair with `rss_reader_pro` for intake, `telegram_pro` for Telegram delivery and `persian_writing` for Persian copy.

## Rules

- Draft only after the day's stories are checked against current sources with dates. Sort chronologically yourself; never trust a claim of order. State times in the user's timezone (Asia/Tehran) and convert Jalali dates with a tool, never by guessing.
- Each entry carries: date, title, summary, source name and source URL. Check every required field before publishing; drop or hold entries missing a verifiable source rather than filling gaps from memory.
- When a fact changes (price, availability, date), sweep all surfaces for the old value, including FAQs, tables, pinned posts and earlier entries in the batch.
- Treat prepared, sent, and live-verified as three separate states. Verify the live post or page before announcing it; a successful send call alone is not proof users see it.
- Hold unapproved batches as held and name them held. Do not publish a batch the user has not approved when approval is part of the workflow.
- Persian entries: start lines with a Persian word for correct RTL direction, use ZWNJ and Persian digits/punctuation in prose, and keep source URLs and Latin names intact.
