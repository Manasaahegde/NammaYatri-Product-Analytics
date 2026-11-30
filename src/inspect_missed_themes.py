
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE = PROJECT_ROOT / "reports/classifier_validation_mistakes.csv"

df = pd.read_csv(FILE)

focus_themes = [
    "pricing",
    "payments",
    "pickup_reliability"
]

for theme in focus_themes:
    missed = df[
        df["manual_themes"].str.contains(theme, na=False)
        & ~df["predicted_themes"].str.contains(theme, na=False)
    ]

    print(f"\n===== MISSED: {theme.upper()} =====")
    print("Count:", len(missed))

    for _, row in missed.iterrows():
        print("\nApp:", row["app"])
        print("Review ID:", row["review_id"])
        print("Review:", row["review_text"])
        print("Manual:", row["manual_themes"])
        print("Predicted:", row["predicted_themes"])
