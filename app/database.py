
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_ROOT / "data" / "news.db"


def init_db():
    """Create the database and articles table if they don't exist."""
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_FILE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS articles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                url TEXT NOT NULL UNIQUE,
                published TEXT,
                source TEXT,
                fetched_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_articles(articles: list[dict]) -> int:
    """Save articles and skip URLs that already exist."""
    inserted_count = 0

    with sqlite3.connect(DB_FILE) as connection:
        for article in articles:
            if not article.get("url"):
                continue

            cursor = connection.execute("""
                INSERT OR IGNORE INTO articles
                (title, description, url, published, source)
                VALUES (?, ?, ?, ?, ?)
            """, (
                article.get("title", "No title"),
                article.get("description", ""),
                article["url"],
                article.get("published", ""),
                article.get("source", ""),
            ))

            inserted_count += cursor.rowcount

    return inserted_count
