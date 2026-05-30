import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openai import OpenAI
from dotenv import load_dotenv
from datetime import date

load_dotenv()
client = OpenAI()


def generate_newsletter(summarized_articles: list[dict], niche: str = "AI & Technology") -> str:
    articles_block = ""
    for i, a in enumerate(summarized_articles, 1):
        articles_block += f"{i}. {a['title']}\n   {a['newsletter_summary']}\n   Read more: {a['link']}\n\n"

    today = date.today().strftime("%B %d, %Y")

    prompt = f"""You are an expert newsletter writer. Using the articles below, write a complete, engaging newsletter issue for {today}.

Niche: {niche}
Tone: Informative, conversational, slightly opinionated — like a smart friend sharing the best AI news of the week.

Structure the newsletter exactly like this:
---
SUBJECT LINE OPTIONS (give 3 variations):
1. 
2. 
3. 

---
NEWSLETTER BODY:

👋 Opening Hook (2-3 sentences that grab attention and set the theme of this issue)

📰 THIS WEEK IN {niche.upper()}

[For each article, write a short section with: a bold headline, 2-3 sentences of context/opinion beyond the summary, and a "→ Read more" link]

💡 Editor's Take (2-3 sentences with your overall opinion on what these stories mean together — the bigger picture)

👋 Sign-Off (warm, 1-2 sentences)
---

Here are the articles:
{articles_block}

Write the full newsletter now. Be engaging, not robotic."""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1500,
        temperature=0.8
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    from agents.researcher import fetch_articles
    from agents.summarizer import summarize_all

    keywords = ["AI", "artificial intelligence", "LLM", "machine learning"]

    print("Step 1: Fetching articles...")
    articles = fetch_articles(keywords, max_articles=4)

    print(f"Step 2: Summarizing {len(articles)} articles...")
    summarized = summarize_all(articles)

    print("Step 3: Generating newsletter draft...\n")
    newsletter = generate_newsletter(summarized, niche="AI & Technology")

    print("=" * 60)
    print(newsletter)
    print("=" * 60)

    with open("newsletter_draft.txt", "w") as f:
        f.write(newsletter)
    print("\n Draft saved to newsletter_draft.txt")