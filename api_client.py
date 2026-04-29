import requests
from datetime import datetime

# 🔐 Replace with your API keys
NEWSAPI_KEY = "419790c390824d71a9c5914e6174e5ef"
GNEWS_KEY = "094be1c6ed4fe951509d949ad90452cf"


def fetch_from_newsapi():
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWSAPI_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        return data.get("articles", [])

    except requests.exceptions.RequestException as e:
        print("Error fetching from NewsAPI:", e)
        return []


def fetch_from_gnews():
    url = f"https://gnews.io/api/v4/top-headlines?lang=en&token={GNEWS_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        return data.get("articles", [])

    except requests.exceptions.RequestException as e:
        print("Error fetching from GNews:", e)
        return []


def fetch_all_news():
    newsapi_articles = fetch_from_newsapi()
    gnews_articles = fetch_from_gnews()

    print(f"Fetched {len(newsapi_articles)} from NewsAPI")
    print(f"Fetched {len(gnews_articles)} from GNews")

    return {
        "newsapi": newsapi_articles,
        "gnews": gnews_articles
    }
    
if __name__ == "__main__":
    data = fetch_all_news()
    print(data)