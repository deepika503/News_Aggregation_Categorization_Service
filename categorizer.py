def categorize_article(article):
    title = article.get("title") or ""
    description = article.get("description") or ""

    text = (title + " " + description).lower()

    categories = {
        "Technology": ["ai", "technology", "software", "app", "computer", "internet"],
        "Business": ["market", "stock", "business", "company", "finance", "economy"],
        "Sports": ["match", "game", "team", "score", "cricket", "football"],
        "Politics": ["government", "election", "minister", "policy", "politics"],
        "Health": ["health", "hospital", "medicine", "doctor", "disease"]
    }

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in text:
                return category

    return "General"


def categorize_news(articles):
    categorized_data = {}

    for article in articles:
        category = categorize_article(article)

        if category not in categorized_data:
            categorized_data[category] = []

        categorized_data[category].append(article)

    for cat, items in categorized_data.items():
        print(f"{cat}: {len(items)} articles")

    return categorized_data