# Extraction notes

## Preferred
- Try simple HTTP fetch + readability-style extraction.

## If the page is dynamic / blocked
- If OpenClaw `web_fetch` is blocked (common reason: domain resolves to private/internal/special-use IP), **fallback to local `curl`**:
  - `curl -L -sS --max-time 30 <url> -o /tmp/clip.html`
  - Then extract readable text (strip script/style, prefer main article container if obvious).
- For X (x.com/twitter.com) status pages: HTML often does *not* include the tweet text. Prefer Playwright (headful if possible) to render and extract `tweetText`.
- Ask user if you should use a headful browser automation skill to open and snapshot the page.
- If login is required, do not proceed without user permission.

## Safety
- Do not paste cookies/tokens into logs.
- Avoid downloading large binaries.
