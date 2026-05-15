"""
sentiment_analyser.py
Week 3 — AI Bootcamp | Amazon Reviews Sentiment Analysis
Uses Claude Haiku for LLM-based classification + TextBlob for baseline comparison
"""

import anthropic
import pandas as pd
import json
import time
import os
from textblob import TextBlob

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are an expert sentiment analysis model trained on product reviews.
Your job is to classify Amazon product reviews with precision and nuance.
Always return ONLY a valid JSON object — no preamble, no markdown fences."""

def textblob_baseline(text):
    blob = TextBlob(text)
    pol = blob.sentiment.polarity
    return {
        "label": "positive" if pol > 0.1 else "negative" if pol < -0.1 else "neutral",
        "polarity": round(pol, 3),
        "subjectivity": round(blob.sentiment.subjectivity, 3)
    }

def claude_analyse(text, product):
    prompt = f"""Classify the sentiment of this Amazon product review.

Return ONLY a valid JSON object with these exact fields:
{{
  "label": "positive" or "neutral" or "negative",
  "score": float 0.0-1.0 (confidence),
  "emotion": single word (e.g. delighted, satisfied, frustrated, disappointed, worried, angry, indifferent),
  "key_phrase": most telling 3-5 word phrase from the review,
  "reason": one sentence explaining the classification
}}

Product: {product}
Review: {text}"""

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}]
    )
    return json.loads(response.content[0].text.strip())

def analyse_dataset(csv_path, output_path, use_claude=True):
    df = pd.read_csv(csv_path)
    print(f"\nLoaded {len(df)} reviews from {csv_path}")
    print(f"Products: {', '.join(df['product'].unique())}\n")

    results = []
    for i, row in df.iterrows():
        baseline = textblob_baseline(row["text"])
        result = {
            "id": row["id"], "product": row["product"], "text": row["text"],
            "tb_label": baseline["label"], "tb_polarity": baseline["polarity"],
            "tb_subjectivity": baseline["subjectivity"],
        }

        if use_claude:
            try:
                ai = claude_analyse(row["text"], row["product"])
                result.update({
                    "label": ai.get("label", baseline["label"]),
                    "score": round(float(ai.get("score", 0.5)), 2),
                    "emotion": ai.get("emotion", ""),
                    "key_phrase": ai.get("key_phrase", ""),
                    "reason": ai.get("reason", "")
                })
                agreement = "match" if result["label"] == result["tb_label"] else "differ"
                print(f"  [{row['id']:02d}] {row['product'][:22]:<22} claude={result['label']:8} tb={result['tb_label']:8} [{agreement}]")
                time.sleep(0.15)
            except Exception as e:
                print(f"  [{row['id']:02d}] Error: {e} — using TextBlob fallback")
                result.update({"label": baseline["label"], "score": abs(baseline["polarity"]),
                                "emotion": "unknown", "key_phrase": "", "reason": str(e)})
        else:
            result.update({"label": baseline["label"], "score": abs(baseline["polarity"]),
                           "emotion": "", "key_phrase": "", "reason": "TextBlob only"})

        results.append(result)

    results_df = pd.DataFrame(results)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    results_df.to_csv(output_path, index=False)

    pos = len(results_df[results_df.label == "positive"])
    neg = len(results_df[results_df.label == "negative"])
    neu = len(results_df[results_df.label == "neutral"])
    total = len(results_df)
    print(f"\nResults: {pos} positive | {neg} negative | {neu} neutral | {total} total")
    return results_df

if __name__ == "__main__":
    analyse_dataset("data/reviews.csv", "output/results.csv", use_claude=True)
