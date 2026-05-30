<div align="center">

<img src="https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/OpenAI-GPT--4o-412991?style=flat-square&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/LangChain-Enabled-1C3C3C?style=flat-square"/>
<img src="https://img.shields.io/badge/License-MIT-green?style=flat-square"/>

<br/><br/>

# Newsletter AI Agent

**A fully autonomous AI pipeline that researches, summarizes, drafts, and delivers your newsletter — with a human approval gate before anything goes out.**

<br/>

[Watch Live Demo](https://www.loom.com/share/3ea63c34952540c389c6b0dd95b0fb48) · [Report Bug](https://github.com/muhammadsohail613/newsletter-ai-agent/issues) · [Request Feature](https://github.com/muhammadsohail613/newsletter-ai-agent/issues)

<br/>

</div>

---

## What It Does

Most newsletter workflows are painful. You spend hours hunting for articles, rewriting summaries, and trying to come up with subject lines that actually get opened. This agent eliminates all of that.

You enter a niche and a few keywords. The agent does the rest.

```
Keywords ──► Research ──► Summarize ──► Draft ──► Review ──► Export
              8+ RSS        GPT-4o       GPT-4o    Human      TXT / HTML
               feeds        mini                   gate
```

---

## Features

| Feature | Description |
|---|---|
| **RSS Research Agent** | Monitors 8+ curated RSS feeds and filters articles by your niche keywords in real time |
| **AI Summarizer** | Converts raw articles into 2-3 sentence newsletter-ready copy using GPT-4o-mini |
| **Newsletter Drafter** | Generates a full draft — opening hook, article sections, editor's take, sign-off — with selectable tone |
| **Subject Line Scorer** | Scores subject lines 0-100 for open-rate potential and suggests improved versions |
| **Social Snippets** | Generates LinkedIn, Twitter/X, and Instagram posts from the newsletter in one click |
| **HTML Export** | Exports a formatted, email-ready HTML file alongside plain text |
| **Human Approval Gate** | No content goes out without a human review and explicit approval |
| **Custom RSS Feeds** | Add your own RSS sources directly from the dashboard |
| **Session History** | Every newsletter generated in a session is saved and re-downloadable |
| **Automation Ready** | Clean architecture designed to plug into n8n, Make, or Zapier |

---

## Tech Stack

- **LLMs** — OpenAI GPT-4o (drafting) + GPT-4o-mini (summarization & scoring)
- **Agent Framework** — LangChain
- **Dashboard** — Streamlit
- **Content Fetching** — feedparser + BeautifulSoup4
- **Environment** — python-dotenv
- **Language** — Python 3.11

---

## Project Structure

```
newsletter-ai-agent/
│
├── agents/
│   ├── __init__.py
│   ├── researcher.py       # Fetches & filters articles from RSS feeds
│   ├── summarizer.py       # Summarizes articles into newsletter copy
│   └── drafter.py          # Generates full newsletter draft + subject lines
│
├── utils/
│   ├── __init__.py
│   └── rss_feeds.py        # Curated list of RSS feed sources
│
├── app.py                  # Streamlit dashboard (main UI)
├── main.py                 # CLI entry point
├── requirements.txt
├── .env.example
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- An OpenAI API key — [get one here](https://platform.openai.com/api-keys)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/muhammadsohail613/newsletter-ai-agent.git
cd newsletter-ai-agent
```

**2. Create and activate a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure your API keys**
```bash
cp .env.example .env
```

Open `.env` and add your keys:
```
OPENAI_API_KEY=sk-...
```

**5. Launch the dashboard**
```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`

---

## How the Pipeline Works

### Step 1 — Research
The researcher agent pulls from 8+ curated RSS feeds (TechCrunch, The Verge, MIT Technology Review, Wired AI, VentureBeat, and more). Articles are filtered in real time against your keywords — only relevant content makes it through.

### Step 2 — Summarize  
Each article is passed to GPT-4o-mini with a carefully engineered prompt that produces concise, engaging summaries in newsletter tone — not the robotic AI output you'd get from a naive prompt.

### Step 3 — Draft
GPT-4o assembles the full newsletter. It writes an opening hook that sets the theme, contextual commentary for each article (not just a summary repeat), an editor's take tying the stories together, and a sign-off. Tone is configurable: Conversational, Professional, Technical, or Executive Brief.

### Step 4 — Review & Approve
The dashboard holds the draft for human review. You can edit directly in the interface, remove individual articles, regenerate, or approve. Nothing is sent until you explicitly approve it.

### Step 5 — Export
Download as plain `.txt` or a styled HTML email file ready to paste into any email platform.

---

## Dashboard Overview

**Tab 1 — Generate Newsletter**
Configure your niche, tone, keywords, and article count. Run the full pipeline and review the output. Edit, approve, or regenerate. Download in your preferred format.

**Tab 2 — Subject Line Scorer**  
Paste up to 5 subject lines. Get an open-rate score (0–100), a verdict, a one-sentence reason, and an improved version for anything scoring below 80.

**Tab 3 — Newsletter History**  
Every newsletter generated in your session is stored here with timestamp, niche, tone, and article count. Re-download any of them at any time.

---

## Automation Integration

The agent is designed to connect to automation platforms with minimal configuration:

- **n8n** — Use the Python node to trigger the pipeline on a schedule
- **Make (Integromat)** — Connect via HTTP module to run and receive the draft
- **Zapier** — Trigger via webhook and push output to your email platform

Email platform integrations supported: **Beehiiv**, **Mailchimp**, **ConvertKit**, **Substack** (via API or copy-paste export)

---

## Roadmap

- [ ] Direct Beehiiv and Mailchimp API integration
- [ ] Automated fact-checking layer
- [ ] RAG pipeline for brand voice fine-tuning
- [ ] Multi-language newsletter support
- [ ] Scheduled auto-run with email delivery

---

## Author

**Sohail** — AI/ML Developer

Top Rated on Upwork · 100% Job Success Score · 50+ Projects Completed

[![YouTube](https://img.shields.io/badge/YouTube-AI%20Perspectives-red?style=flat-square&logo=youtube)](https://www.youtube.com/@aiperspectivess)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=flat-square&logo=linkedin)](https://linkedin.com/in/yourprofile)
[![Upwork](https://img.shields.io/badge/Upwork-Hire%20Me-6FDA44?style=flat-square&logo=upwork)](https://upwork.com/yourprofile)
[![GitHub](https://img.shields.io/badge/GitHub-muhammadsohail613-181717?style=flat-square&logo=github)](https://github.com/muhammadsohail613)

---

<div align="center">

If this project helped you, consider giving it a star.

</div>