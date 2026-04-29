import sqlite3


def create_connection():
    conn = sqlite3.connect("news.db")
    return conn


def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS news (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        source TEXT,
        category TEXT,
        published_date TEXT,
        url TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()


def insert_articles(categorized_data):
    conn = create_connection()
    cursor = conn.cursor()

    for category, articles in categorized_data.items():
        for article in articles:
            try:
                cursor.execute("""
                INSERT INTO news (title, description, source, category, published_date, url)
                VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    article.get("title"),
                    article.get("description"),
                    article.get("source"),
                    category,
                    article.get("published_date"),
                    article.get("url")
                ))
            except sqlite3.IntegrityError:
                # Skip duplicate URLs
                continue

    conn.commit()
    conn.close()

    print("Data stored successfully.")


def fetch_all_articles():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM news")
    rows = cursor.fetchall()

    conn.close()
    return rows