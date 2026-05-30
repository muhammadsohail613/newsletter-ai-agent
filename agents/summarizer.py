import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()


def summarize_article(article: dict) -> dict:
    title = article.get("title", "")
    raw_summary = article.get("summary", "")
    source = article.get("source", "")

    prompt = f"""You are a newsletter editor. Summarize the following article in 2-3 crisp, engaging sentences suitable for a newsletter audience interested in AI and technology.
Be informative but conversational. Do not start with "This article".

Article Title: {title}
Source: {source}
Content: {raw_summary}

Write only the summary, nothing else."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200,
        temperature=0.7
    )

    return {
        **article,
        "newsletter_summary": response.choices[0].message.content.strip()
    }


def summarize_all(articles: list[dict]) -> list[dict]:
    summarized = []
    for i, article in enumerate(articles, 1):
        print(f"  Summarizing {i}/{len(articles)}: {article['title'][:60]}...")
        summarized.append(summarize_article(article))
    return summarized


if __name__ == "__main__":
    from agents.researcher import fetch_articles

    keywords = ["AI", "artificial intelligence", "LLM", "machine learning"]
    print("Fetching articles...")
    articles = fetch_articles(keywords, max_articles=3)

    print(f"\nSummarizing {len(articles)} articles...\n")
    summarized = summarize_all(articles)

    for i, a in enumerate(summarized, 1):
        print(f"{i}. {a['title']}")
        print(f"   {a['newsletter_summary']}")
        print()