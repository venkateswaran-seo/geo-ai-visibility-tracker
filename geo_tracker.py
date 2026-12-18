"""
GEO AI Visibility Tracker
Scores brand mentions across AI answer engines from manual or API checking.
No API keys or client data included.
Author: Venkateswaran C
"""

import pandas as pd

def calculate_visibility(df):
    """
    Expected columns:
    date, engine, prompt, category, brand_mentioned, position,
    competitors_mentioned, citation_url, sentiment
    brand_mentioned: 1 for yes, 0 for no
    """
    summary = df.groupby("engine").agg(
        total_prompts=("prompt", "count"),
        mentions=("brand_mentioned", "sum"),
        avg_position=("position", "mean"),
    ).reset_index()

    summary["visibility_score_pct"] = (
        summary["mentions"] / summary["total_prompts"] * 100
    ).round(1)
    summary["avg_position"] = summary["avg_position"].round(1)
    return summary.sort_values("visibility_score_pct", ascending=False)

def category_visibility(df):
    summary = df.groupby(["engine", "category"]).agg(
        total_prompts=("prompt", "count"),
        mentions=("brand_mentioned", "sum"),
    ).reset_index()
    summary["visibility_score_pct"] = (
        summary["mentions"] / summary["total_prompts"] * 100
    ).round(1)
    return summary

def competitor_frequency(df):
    competitors = (
        df["competitors_mentioned"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
    )
    return competitors.value_counts().reset_index(
        names=["competitor", "mention_count"]
    )

if __name__ == "__main__":
    # Replace with your tracking sheet exported as CSV
    data = pd.read_csv("geo_tracking.csv")

    print("AI Visibility by Engine")
    print(calculate_visibility(data).to_string(index=False))

    print("\nAI Visibility by Category")
    print(category_visibility(data).to_string(index=False))

    print("\nCompetitor Mentions")
    print(competitor_frequency(data).to_string(index=False))
