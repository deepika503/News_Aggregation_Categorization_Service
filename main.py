from fastapi import FastAPI
from api_client import fetch_all_news
from normalizer import normalize_all
from deduplicator import remove_duplicates
from categorizer import categorize_news
from storage import create_table, insert_articles

app = FastAPI()


@app.get("/")
def home():
    return {"message": "News Aggregation API is running 🚀"}


@app.get("/news")
def get_news():
    # Step 1: Fetch
    raw_data = fetch_all_news()

    # Step 2: Normalize
    normalized_data = normalize_all(raw_data)

    # Step 3: Remove duplicates
    unique_data = remove_duplicates(normalized_data)

    # Step 4: Categorize
    categorized_data = categorize_news(unique_data)

    # Step 5: Store in DB
    create_table()
    insert_articles(categorized_data)

    # Step 6: Format output
    response = []

    for category, articles in categorized_data.items():
        response.append({
            "category": category,
            "total_articles": len(articles),
            "articles": [
                {
                    "title": a.get("title"),
                    "source": a.get("source"),
                    "published_date": a.get("published_date"),
                    "url": a.get("url")
                }
                for a in articles
            ]
        })

    return response