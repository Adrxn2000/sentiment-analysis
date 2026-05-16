# SentimentIQ — Amazon Reviews Sentiment Analyser
**Week 3 Project | Clickatell AI Bootcamp 2026**
**Author:** Adrian Majavu | **Date:** May 2026

An end-to-end sentiment analysis pipeline for Amazon product reviews, combining **Claude Haiku** (LLM-based) with **TextBlob** (rule-based baseline) and an interactive HTML dashboard.

---

## Live Demo
**Dashboard:** https://Adrxn2000.github.io/sentiment-analysis/sentiment-dashboard.html
**Repository:** https://github.com/Adrxn2000/sentiment-analysis

---

## What it does
- Loads 50 Amazon product reviews across 10 product categories
- Runs TextBlob for fast rule-based polarity scoring (baseline)
- Calls Claude Haiku API for nuanced AI classification: label, emotion, key phrase, and reasoning
- Saves all labelled results to CSV
- Visualises everything in a live interactive HTML dashboard

---

## Technical Explanation

### How the AI Works

This project uses a **dual-model approach** to sentiment analysis:

#### Model 1 — TextBlob (Rule-Based Baseline)
TextBlob uses a pre-built lexicon (dictionary of words with pre-assigned sentiment scores) to calculate a **polarity score** between -1.0 (very negative) and +1.0 (very positive). It is fast and requires no API, but it has a major weakness — it cannot understand context, sarcasm, or irony.

Example failure:
> *"Absolute disgrace. Avoid at all costs."*
> TextBlob scores this as **positive (0.20)** because it detects the word "absolute" as slightly positive — completely wrong.

#### Model 2 — Claude Haiku (LLM-Based Classification)
Claude Haiku is a Large Language Model (LLM) that reads and *understands* the full context of a review. Instead of matching words to a dictionary, it reasons about what the reviewer actually meant.

The model is called via the **Anthropic API** with a carefully engineered prompt that instructs it to return structured JSON:

```json
{
  "label": "positive / neutral / negative",
  "score": 0.0 to 1.0,
  "emotion": "single descriptive word",
  "key_phrase": "most telling phrase from review",
  "reason": "one sentence explanation"
}
```

#### Why Structured JSON Output?
Prompting the model to return JSON (instead of free text) was a key engineering decision. It means:
- Results are directly parseable with Python's `json.loads()`
- All 50 results can be aggregated into a DataFrame instantly
- No post-processing or regex needed
- The dashboard can render results dynamically

### Why These Tools?

| Tool | Why chosen |
|------|-----------|
| Claude Haiku | Fastest and most affordable Anthropic model — ideal for classifying 50 short texts |
| TextBlob | Industry-standard baseline — allows comparison to show LLM superiority |
| pandas | Best Python library for CSV loading, filtering, and aggregation |
| HTML/CSS/JS | No server required — dashboard runs in any browser, easy to share and demo |
| GitHub Pages | Free static hosting — turns the HTML file into a live shareable URL instantly |

### How the Prompt Was Engineered

The system prompt follows the **RCCO structure** taught in Week 1:

- **Role:** "You are an expert sentiment analysis model trained on product reviews"
- **Context:** The product name and review text are passed with each request
- **Constraints:** "Return ONLY a valid JSON object — no preamble, no markdown fences"
- **Output:** Exact JSON schema with field names and value types specified

Specifying the output format in the constraints was critical — without it, Claude would wrap the JSON in markdown code fences (```json) which breaks `json.loads()`.

### Data Flow Architecture

```
data/reviews.csv
      │
      ├─► TextBlob         → polarity score, rule-based label
      │
      └─► Claude Haiku API → label, score, emotion, key_phrase, reason
                │
                └──► output/results.csv
                           │
                           └──► sentiment-dashboard.html
                                      │
                                      ├── Filter by sentiment / product
                                      ├── Donut chart + bar charts
                                      ├── Per-review detail panel
                                      └── Live AI re-analysis button
```

### Key Technical Decisions & Trade-offs

**Decision 1: Why not use a pre-trained ML model (e.g. BERT)?**
A pre-trained transformer like BERT would require local GPU resources, complex setup, and fine-tuning on product review data. Claude Haiku achieves better accuracy out of the box via the API with zero setup — the right trade-off for a bootcamp project.

**Decision 2: Why keep TextBlob alongside Claude?**
Running both models and comparing them adds analytical depth. The 20% disagreement rate between TextBlob and Claude became one of the key findings in the insights report — showing *why* LLM-based analysis is superior for real-world text.

**Decision 3: Why HTML/JS dashboard instead of Streamlit?**
Streamlit requires a running Python server. An HTML file works in any browser with zero dependencies — easier to share, host on GitHub Pages, and demonstrate to assessors.

---

## Setup & Running Locally

```bash
# 1. Clone the repo
git clone https://github.com/Adrxn2000/sentiment-analysis.git
cd sentiment-analysis

# 2. Install dependencies
pip install anthropic pandas textblob

# 3. Set your API key
export ANTHROPIC_API_KEY=your-key-here   # Mac/Linux
set ANTHROPIC_API_KEY=your-key-here      # Windows

# 4. Run the analysis
python sentiment_analyser.py

# 5. Open the dashboard
# Just double-click sentiment-dashboard.html in your file explorer
```

---

## Project Structure

```
sentiment-analysis/
├── reviews.csv                  # 50 Amazon product reviews dataset
├── results.csv                  # Labelled output with AI classifications
├── sentiment_analyser.py        # Main analysis script (Claude + TextBlob)
├── sentiment-dashboard.html     # Interactive HTML/JS dashboard
├── insights-report.md           # Full written insights report
└── README.md                    # This file
```

---

## Key Findings

- **72% positive** sentiment across 50 reviews
- **Durability** is the #1 driver of negative reviews — 5 of 7 negative reviews mention products breaking within 1–3 months
- **TextBlob misclassifies 20% of reviews** that Claude correctly identifies — proving LLMs handle real-world text better than rule-based systems
- **USB-C Hub and Wireless Mouse** have the highest negative rates (40%) — flagged as quality risk categories

---

## Measurable Outcomes Achieved

- ✅ Working sentiment analysis solution (live at GitHub Pages)
- ✅ Ability to interpret data using AI (dual-model comparison + 3 insights)
- ✅ Documented individual project (README + insights report + GitHub repo)

---

*CAPACITI × Clickatell AI Bootcamp — Week 3 — May 2026*
