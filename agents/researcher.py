import feedparser
import requests
from bs4 import BeautifulSoup
from utils.rss_feeds import RSS_FEEDS


def fetch_articles(niche_keywords: list[str], max_articles: int = 10) -> list[dict]:
    articles = []

    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries:
                title = entry.get("title", "")
                summary = entry.get("summary", "")
                link = entry.get("link", "")
                published = entry.get("published", "")

                combined_text = (title + " " + summary).lower()
                if any(kw.lower() in combined_text for kw in niche_keywords):
                    articles.append({
                        "title": title,
                        "summary": summary,
                        "link": link,
                        "published": published,
                        "source": feed.feed.get("title", feed_url),
                    })

                if len(articles) >= max_articles:
                    break

        except Exception as e:
            print(f"[researcher] Failed to fetch {feed_url}: {e}")
            continue

    return articles[:max_articles]


if __name__ == "__main__":
    keywords = ["AI", "artificial intelligence", "LLM", "machine learning"]
    results = fetch_articles(keywords, max_articles=5)
    print(f"\n Found {len(results)} articles:\n")
    for i, a in enumerate(results, 1):
        print(f"{i}. {a['title']}")
        print(f"   Source: {a['source']}")
        print(f"   Link: {a['link']}")
        print()