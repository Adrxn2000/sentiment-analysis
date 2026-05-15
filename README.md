# SentimentIQ — Amazon Reviews Sentiment Analyser
**Week 3 Project | Clickatell AI Bootcamp 2026**

An end-to-end sentiment analysis pipeline for Amazon product reviews, combining **Claude Haiku** (LLM-based) with **TextBlob** (rule-based baseline) and an interactive HTML dashboard.

---

## What it does

- Loads a CSV of product reviews
- Runs TextBlob for fast polarity scoring
- Calls Claude Haiku API for nuanced classification: label, emotion, key phrase, and reasoning
- Saves labelled results to CSV
- Visualises everything in a live interactive dashboard

## Demo

Open `sentiment-dashboard.html` in any browser — no server needed.

Features:
- Filter by sentiment or product category
- Click any review to see full AI analysis
- "Run AI Deep Analysis" button re-analyses 13 key reviews live via Claude
- Donut chart, product satisfaction bars, and 3 key insights

---

## Setup

```bash
git clone https://github.com/your-username/week3-sentiment
cd week3-sentiment
pip install anthropic pandas textblob
export ANTHROPIC_API_KEY=your-key-here
python sentiment_analyser.py
```

## Project Structure

```
week3-sentiment/
├── data/
│   └── reviews.csv          # 50 Amazon product reviews
├── output/
│   └── results.csv          # Labelled results (generated)
├── sentiment_analyser.py    # Main analysis script
├── sentiment-dashboard.html # Interactive dashboard
├── insights-report.md       # Full insights report
└── README.md
```

## Key Findings

- **72% positive** sentiment across 50 reviews
- **Durability** is the #1 driver of negative reviews
- TextBlob misclassifies **20% of reviews** that Claude correctly identifies
- USB-C Hub and Wireless Mouse have the highest negative rates (40%)

## Tech Stack

| Tool | Purpose |
|------|---------|
| Claude Haiku | LLM sentiment classification |
| TextBlob | Baseline polarity scoring |
| Python / pandas | Data processing |
| HTML / CSS / JS | Interactive dashboard |

---

*CAPACITI × Clickatell AI Bootcamp — May 2026*
