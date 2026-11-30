
import pandas as pd
from pathlib import Path

# Load original cleaned dataset
original = pd.read_csv("data/processed/reviews_cleaned.csv")

# Load additional Rapido reviews
extended = pd.read_csv("data/raw/rapido_extended_raw.csv")

# Remove original Rapido reviews from the extended collection
original_rapido_ids = set(
    original.loc[original["app"] == "Rapido", "review_id"]
)

extended_new = extended[
    ~extended["review_id"].isin(original_rapido_ids)
].copy()

# Standardise date format
for df in [original, extended_new]:
    df["review_date"] = pd.to_datetime(
        df["review_date"], errors="coerce", utc=True
    )
    df["app_version"] = df["app_version"].fillna("unknown")

# Combine without changing the original raw file
combined = pd.concat(
    [original, extended_new],
    ignore_index=True
)

combined = combined.drop_duplicates(
    subset=["app", "review_id"]
)

# Add year-month and theme eligibility
combined["year_month"] = (
    combined["review_date"].dt.strftime("%Y-%m")
)

combined["suitable_for_themes"] = (
    combined["review_text"]
    .fillna("")
    .str.findall(r"\b[\w]+\b")
    .str.len() >= 3
)

# Save combined dataset
output = Path("data/processed/reviews_analysis_master.csv")
combined.to_csv(output, index=False, encoding="utf-8-sig")

print("Combined dataset:", len(combined))
print("\nReviews by app:")
print(combined.groupby("app").size())

print("\nDate range by app:")
print(combined.groupby("app")["review_date"].agg(["min", "max"]))

print("\nSaved to:", output)
