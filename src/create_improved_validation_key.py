
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

IMPROVED_FILE = (
    PROJECT_ROOT / "data/processed/reviews_theme_improved.csv"
)

VALIDATION_FILE = (
    PROJECT_ROOT / "data/processed/validation_sample_blind.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data/processed/validation_sample_key_improved_private.csv"
)

# Read improved predictions and manually labelled review IDs
improved_df = pd.read_csv(IMPROVED_FILE)
validation_df = pd.read_csv(VALIDATION_FILE)

# Keep predictions only for the 124 manually labelled reviews
improved_key = validation_df[["app", "review_id"]].merge(
    improved_df[["app", "review_id", "matched_themes"]],
    on=["app", "review_id"],
    how="left",
    validate="one_to_one"
)

if improved_key["matched_themes"].isna().any():
    raise ValueError("Some validation reviews have no improved prediction.")

improved_key.to_csv(OUTPUT_FILE, index=False)

print("Improved validation key created!")
print("Matched reviews:", len(improved_key))
print("Saved to:", OUTPUT_FILE)
