
import ast
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "reviews_theme_baseline.csv"


def parse_themes(value):
    if pd.isna(value) or not str(value).strip():
        return []

    try:
        result = ast.literal_eval(str(value))
        return result if isinstance(result, list) else []
    except (ValueError, SyntaxError):
        return []


def main():
    df = pd.read_csv(INPUT_FILE)

    df["matched_themes"] = df["matched_themes"].apply(parse_themes)

    # Convert multi-label themes into individual rows
    themes = df.explode("matched_themes")
    themes = themes.dropna(subset=["matched_themes"])

    # Overall theme frequency
   

    # Theme frequency by app
    # Overall theme frequency
    print("\n===== OVERALL THEME FREQUENCY =====")

    overall = (
        themes.groupby("matched_themes")
        .agg(
            theme_occurrences=("review_id", "size"),
            unique_reviews=("review_id", "nunique")
        )
       .sort_values(by="unique_reviews", ascending=False)
    )

    print(overall.to_string())

    # Negative reviews only (1 and 2 stars)
    print("\n===== NEGATIVE REVIEW THEMES =====")
    negative = themes[themes["rating"] <= 2]

    negative_summary = (
        negative.groupby(["app", "matched_themes"])
        .size()
        .sort_values(ascending=False)
    )
    print(negative_summary.to_string())

    print("\nAnalysis completed.")


if __name__ == "__main__":
    main()
