def remove_duplicates(articles):
    unique_articles = []
    seen_urls = set()
    seen_titles = set()

    for article in articles:
        url = article.get("url")
        title = article.get("title")

        # Skip if URL already seen
        if url and url in seen_urls:
            continue

        # Skip if title already seen
        if title and title in seen_titles:
            continue

        # Add to sets
        if url:
            seen_urls.add(url)
        if title:
            seen_titles.add(title)

        unique_articles.append(article)

    print(f"Removed duplicates. Remaining articles: {len(unique_articles)}")

    return unique_articles