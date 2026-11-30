
import logging

from .news_fetcher import fetch_news


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)



import logging

from .database import init_db, save_articles
from .news_fetcher import fetch_news

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def main():
    logging.info("Starting Daily AI Newsletter...")

    # Initialize SQLite database
    init_db()

    # Fetch RSS articles
    articles = fetch_news()

    # Save articles without duplicates
    inserted_count = save_articles(articles)

    logging.info("Total articles fetched: %s", len(articles))
    logging.info("New articles saved: %s", inserted_count)

    logging.info("News collection completed.")


if __name__ == "__main__":
    main()
