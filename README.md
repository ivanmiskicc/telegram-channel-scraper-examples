# Telegram Channel Scraper API: Python, JavaScript, n8n and MCP examples

Extract messages, numeric views, **views per hour (`viewsPerHour`)**, reactions, photo/video URLs, link previews,
forwards and channel subscriber metadata from **public Telegram channels (`t.me/s/`)** — with **no Telegram account,
phone number, API hash, session string or proxies**.

These examples call [Telegram Channel Scraper API: Public Posts](https://apify.com/miskic/telegram-channel-scraper) on
Apify, which costs **$0.15 per 1,000 messages** on Starter (vs $0.50–$1.50 on top Telegram scrapers, plus
$0.001/channel). The free Apify plan ($5/month credit) covers ~30,000 public Telegram messages.

## What you get

One row per public Telegram channel message:

| Field | Example |
|---|---|
| `messageKey` / `messageId` | `"durov/584"` / `584` |
| `channelUsername` / `channelTitle` / `channelVerified` | `"durov"` / `"Pavel Durov"` / `true` |
| `channelSubscribers` / `channelSubscribersCount` | `"9.62M"` / `9620000` |
| `url` / `type` / `date` | `"https://t.me/durov/584"` / `"photo"` / `"2026-12-09T19:30:05.000Z"` |
| `text` / `author` | Plain message text and channel/author signature |
| `viewsRaw` / `viewsCount` / `viewsPerHour` | `"1.63M"` / `1630000` / `3987.7` |
| `reactionsCount` / `reactions` | `54950` / `[{"emoji": "⭐", "count": 9300, "paid": true}]` |
| `isForwarded` / `forwardedFrom` / `replyToId` | Forwarding metadata and reply target ID |
| `photos` / `videos` / `linkPreview` | Media URLs and embedded preview card |

Real sample rows are in [sample-output.json](sample-output.json).

## Quick start

1. Create a free account at [apify.com](https://apify.com) and copy your API token from **Settings → API & Integrations**.
2. Pick an example:
   - [Python](python/run.py): scrapes recent original posts from public tech channels (`durov`, `telegram`) and saves `messages.csv`.
   - [JavaScript](javascript/run.mjs): monitors public channels for new posts (`onlyNew: true`) and prints JSON.
   - [n8n](n8n/workflow.json): hourly public Telegram channel monitor. Import with **Workflows → Import from file**.

### Python

```bash
pip install "apify-client>=3"
APIFY_TOKEN=your_token python python/run.py
```

### JavaScript

```bash
npm install apify-client
APIFY_TOKEN=your_token node javascript/run.mjs
```

### Any language, one HTTP call

```bash
curl -X POST "https://api.apify.com/v2/acts/miskic~telegram-channel-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "channels": ["durov", "telegram"],
    "maxMessages": 40,
    "lastNDays": 14,
    "excludeForwarded": true
  }'
```

### AI agents (MCP)

Connect Claude, ChatGPT, Cursor or any MCP client directly to this Actor:

```text
https://mcp.apify.com?tools=miskic/telegram-channel-scraper
```

## Input

| Field | What it does | Example |
|---|---|---|
| `channels` | Public channel handles or URLs (`durov`, `@telegram`, `https://t.me/s/durov`) | `["durov", "telegram"]` |
| `maxMessages` | Max messages per channel, newest first (1–1,000; 60 on Free) | `100` |
| `keywords` / `excludeKeywords` | Include or exclude keywords ($0 filtered rows) | `["AI"]` / `["promo"]` |
| `lastNDays` / `afterDate` / `beforeDate` / `afterMessageId` | Date & ID filters with automatic early stop on older pages | `7` / `"2026-12-01"` / `550` |
| `minViews` / `minReactions` / `mediaTypes` | Engagement and media format filters (`text`, `photo`, `video`) | `10000` / `50` / `["photo"]` |
| `excludeForwarded` / `onlyWithMedia` / `onlyWithLinks` | Content filters ($0 for dropped rows) | `true` |
| `extractEntities` | Auto-extract `emails`, `urls`, `hashtags`, `@mentions` & linked channels (included free) | `true` |
| `onlyNew` / `trackChanges` / `monitorName` | Scheduled new-post alerts or view/reaction growth tracking | `true` / `"tech-channels-hourly"` |

## Scope & compliance

- Reads **public Telegram channels only** (channels with public `t.me/s/<username>` web preview enabled).
- Does not log in with a Telegram account and cannot access private groups, invite-only links (`t.me/+...`), direct messages or subscriber lists.

## FAQ

**Can I migrate from other Telegram scrapers without changing my input?**
Yes — `channels`, `channelUrls`, `usernames`, `startUrls`, `maxMessages`, `maxPosts` and `maxItems` work as drop-in
fields. See the [migration guide](https://ivanmiskicc.github.io/switch-from-telegram-channel-scraper.html).

**Do filtered-out messages cost anything?** No — messages dropped by `keywords`, date cutoffs, `minViews`,
`excludeForwarded`, `onlyWithMedia`, `onlyWithLinks` or `onlyNew` cost $0.

## Links

- [Telegram Channel Scraper API on Apify](https://apify.com/miskic/telegram-channel-scraper)
- [Migration guide from other Telegram scrapers](https://ivanmiskicc.github.io/switch-from-telegram-channel-scraper.html)
- [Amazon Reviews Scraper examples](https://github.com/ivanmiskicc/amazon-reviews-scraper-examples)
- [Google Shopping Scraper examples](https://github.com/ivanmiskicc/google-shopping-scraper-examples)
- [Google News Scraper examples](https://github.com/ivanmiskicc/google-news-scraper-examples)
- [All scrapers & docs](https://ivanmiskicc.github.io)

MIT licensed examples. Questions: open an issue.
