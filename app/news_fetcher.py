
import json
import logging
from pathlib import Path

import feedparser

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FEEDS_FILE = PROJECT_ROOT / "config" / "feeds.json"


def load_feeds() -> list[dict]:
    """Load RSS feed configurations."""
    with FEEDS_FILE.open(encoding="utf-8") as file:
        return json.load(file)["feeds"]


def fetch_news() -> list[dict]:
    """Fetch and normalize articles from configured RSS feeds."""
    feeds = load_feeds()
    articles = []

    for feed in feeds:
        logger.info("Fetching news from %s", feed["name"])

        parsed_feed = feedparser.parse(feed["url"])

        if parsed_feed.bozo:
            logger.warning("Feed may have parsing issues: %s", feed["name"])

        for entry in parsed_feed.entries:
            article = {
                "title": entry.get("title", "No title"),
                "description": entry.get(
                    "summary",
                    entry.get("description", "")
                ),
                "url": entry.get("link", ""),
                "published": entry.get("published", ""),
                "source": feed["name"],
            }

            if article["url"]:
                articles.append(article)

    logger.info("Total articles fetched: %s", len(articles))

    return articles
