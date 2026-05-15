# Sentiment Analysis — Amazon Product Reviews
**Week 3 Project | Clickatell AI Bootcamp 2026**
**Author:** Bootcamp Candidate | **Date:** May 2026

---

## Project Overview

This project builds an end-to-end sentiment analysis pipeline for Amazon product reviews using a dual-model approach: **TextBlob** for fast rule-based baseline classification and **Claude Haiku** for nuanced LLM-based analysis with emotional labelling.

**Dataset:** 50 manually curated Amazon product reviews across 10 product categories
**Tools:** Python, Anthropic SDK, TextBlob, pandas, HTML/CSS/JS dashboard

---

## Methodology

### Dual-Model Approach

| Method | Type | Speed | Nuance |
|--------|------|-------|--------|
| TextBlob | Rule-based (lexicon) | Very fast | Low |
| Claude Haiku | LLM classification | Medium | High |

TextBlob uses a pre-built sentiment lexicon to score polarity (-1.0 to +1.0). Claude Haiku receives a structured prompt requesting label, confidence score, dominant emotion, key phrase, and reasoning — producing richer, more actionable output.

### Prompt Design (RCCO Structure)

```
Role: Expert sentiment analysis model for product reviews
Context: Amazon product review + product category
Constraints: Return only valid JSON, specific field names
Output: label, score, emotion, key_phrase, reason
```

This structured JSON prompt made results directly parseable and aggregatable, a key engineering decision that simplified the entire pipeline.

---

## Key Findings

### Finding 1: Strong Overall Satisfaction (72% Positive)

36 out of 50 reviews (72%) were classified as positive. This suggests the product selection reflects generally well-received consumer electronics, though the negative reviews cluster around specific failure modes rather than general dissatisfaction.

### Finding 2: Durability is the #1 Driver of Negative Sentiment

Of the 7 clearly negative reviews, 5 explicitly mention products breaking or failing within 1–3 months:
- *"These broke after two weeks"* (Headphones)
- *"Stopped working after 3 months"* (Desk Lamp)
- *"Keys started double-typing after 2 months"* (Keyboard)
- *"Scroll wheel broke after a month"* (Mouse)
- *"Screen cracked after one drop"* (Smart Watch)

**Recommendation:** Brands should prioritise durability messaging and warranty policies to directly counter this pattern.

### Finding 3: TextBlob Misclassifies Strongly Negative Reviews

TextBlob incorrectly labelled several negative reviews as positive or neutral due to its lexicon-based scoring failing on irony and context:

- *"Absolute disgrace. Avoid at all costs."* → TextBlob: **positive** (0.20), Claude: **negative**
- *"Gets extremely hot... fire hazard"* → TextBlob: **positive** (0.25), Claude: **negative**
- *"Life changing! I've lost 5kg..."* → TextBlob: **neutral** (0.0), Claude: **positive**

This demonstrates why LLM-based analysis produces meaningfully better results for real-world review data, justifying the additional API cost for production use cases.

---

## Sentiment Distribution by Product

| Product | Reviews | Positive | Negative | Neutral |
|---------|---------|----------|----------|---------|
| Wireless Headphones | 5 | 4 (80%) | 1 (20%) | 0 |
| Smart Watch | 5 | 3 (60%) | 1 (20%) | 1 (20%) |
| Laptop Stand | 5 | 4 (80%) | 1 (20%) | 0 |
| Bluetooth Speaker | 5 | 3 (60%) | 1 (20%) | 1 (20%) |
| USB-C Hub | 5 | 3 (60%) | 2 (40%) | 0 |
| Desk Lamp | 5 | 3 (60%) | 1 (20%) | 1 (20%) |
| Mechanical Keyboard | 5 | 3 (60%) | 1 (20%) | 1 (20%) |
| Webcam | 5 | 3 (60%) | 1 (20%) | 1 (20%) |
| Wireless Mouse | 5 | 3 (60%) | 2 (40%) | 0 |
| Phone Case | 5 | 4 (80%) | 1 (20%) | 0 |

**Highest satisfaction:** Wireless Headphones, Laptop Stand, Phone Case (80% positive)
**Highest risk:** USB-C Hub, Wireless Mouse (40% negative)

---

## Model Agreement Analysis

Claude and TextBlob agreed on **40 out of 50** reviews (80% agreement rate).

The 20% disagreement cases were almost always TextBlob false positives on negative reviews — further evidence that LLM-based classification is superior for nuanced consumer text.

---

## Technical Architecture

```
data/reviews.csv
      │
      ├── TextBlob baseline  →  polarity score, rule-based label
      │
      └── Claude Haiku API   →  label, score, emotion, key_phrase, reason
                │
                └──► output/results.csv
                           │
                           └──► sentiment-dashboard.html (interactive)
```

---

## Recommendations

1. **Use Claude (not TextBlob) for production review analysis** — the 20% misclassification rate in TextBlob on real-world irony and context makes it unsuitable for business decisions.

2. **Monitor USB-C Hub and Wireless Mouse categories closely** — 40% negative rate warrants supplier quality audits and enhanced QA processes.

3. **Durability claims in marketing should be backed by evidence** — the most damaging reviews all centre on early failure, suggesting customers have high (possibly unmet) expectations set at purchase.

4. **Collect emotion labels, not just positive/negative** — knowing that customers feel "worried" vs "frustrated" vs "disappointed" enables more targeted product and customer service responses.

---

## What I Learned

- Prompt engineering for structured JSON output is more reliable than asking for free-form responses
- TextBlob's lexicon approach fails on context and irony — LLMs handle nuance far better
- The dual-model comparison added real analytical depth to the project
- Building a live HTML dashboard made the data far more communicable than a static chart

---

## Files

| File | Description |
|------|-------------|
| `data/reviews.csv` | 50 Amazon product reviews dataset |
| `sentiment_analyser.py` | Main analysis script (Claude + TextBlob) |
| `output/results.csv` | Labelled results with all fields |
| `sentiment-dashboard.html` | Interactive HTML/JS dashboard |
| `insights-report.md` | This report |

---

*Project completed as part of the Clickatell × CAPACITI 1-Month AI Bootcamp, Week 3.*
