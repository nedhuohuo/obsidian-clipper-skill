#!/usr/bin/env python3
"""Fetch X (Twitter) status text using Playwright.

This is an *optional* helper for dynamic pages where plain HTTP fetch (web_fetch/curl)
won't include the post content.

It is designed to be called by other scripts (e.g., clip_url.py) and prints JSON.

Requirements (user-managed):
  pip install playwright
  playwright install chromium

Notes:
- Prefer headful/persistent contexts when using your own Chrome profile, but that
  increases account-risk. This script defaults to a fresh context.
- For safest operation: low frequency, read-only.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True, help="X status URL")
    ap.add_argument("--timeout", type=int, default=30000)
    ap.add_argument("--headless", action="store_true", help="Run headless (default: headful)")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright  # type: ignore
    except Exception as e:
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": f"playwright_not_available: {e}",
                    "hint": "pip install playwright && playwright install chromium",
                },
                ensure_ascii=False,
            )
        )
        return 3

    url = args.url

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=args.headless)
        context = browser.new_context(
            viewport={"width": 1280, "height": 900},
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122 Safari/537.36",
        )
        page = context.new_page()

        page.goto(url, wait_until="domcontentloaded", timeout=args.timeout)
        # X is very dynamic; give it a moment.
        page.wait_for_timeout(1500)

        # Try to wait for the tweet text container.
        tweet_text = ""
        author = ""
        handle = ""
        timestamp = ""

        # Sometimes the post is behind a login wall; detect common text.
        body_text = page.inner_text("body") if page.is_visible("body") else ""
        if "Sign in" in body_text and "X" in body_text and "Log in" in body_text:
            # best-effort; still attempt selectors
            pass

        try:
            # Primary selector for tweet content.
            page.wait_for_selector('article div[data-testid="tweetText"]', timeout=8000)
            tweet_text = page.locator('article div[data-testid="tweetText"]').first.inner_text().strip()
        except Exception:
            tweet_text = ""

        try:
            # Author display name and handle are usually in the first article header.
            header = page.locator("article").first
            # handle like @xxx
            handle_candidates = header.locator('a[href^="/"] span').all_inner_texts()
            for t in handle_candidates:
                if t.startswith("@"):  # pick first handle
                    handle = t.strip()
                    break
        except Exception:
            handle = ""

        try:
            # Timestamp in <time datetime="...">
            t = page.locator("article time").first
            timestamp = t.get_attribute("datetime") or ""
        except Exception:
            timestamp = ""

        # crude author name: first strong text in article
        try:
            author = page.locator("article").first.locator("div").first.inner_text().split("\n")[0].strip()
        except Exception:
            author = ""

        # Always capture final URL (redirects)
        final_url = page.url

        context.close()
        browser.close()

    ok = bool(tweet_text)
    print(
        json.dumps(
            {
                "ok": ok,
                "url": final_url,
                "author": author,
                "handle": handle,
                "timestamp": timestamp,
                "text": tweet_text,
                "fetched_at": datetime.utcnow().isoformat() + "Z",
            },
            ensure_ascii=False,
        )
    )
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
