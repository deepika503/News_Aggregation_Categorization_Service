def normalize_newsapi(articles):
    normalized = []

    for article in articles:
        normalized.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "source": article.get("source", {}).get("name"),
            "published_date": article.get("publishedAt"),
            "url": article.get("url")
        })

    return normalized


def normalize_gnews(articles):
    normalized = []

    for article in articles:
        normalized.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "source": article.get("source", {}).get("name"),
            "published_date": article.get("publishedAt"),
            "url": article.get("url")
        })

    return normalized


def normalize_all(raw_data):
    newsapi_data = normalize_newsapi(raw_data.get("newsapi", []))
    gnews_data = normalize_gnews(raw_data.get("gnews", []))

    combined = newsapi_data + gnews_data

    print(f"Total normalized articles: {len(combined)}")

    return combined