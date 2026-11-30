
import pandas as pd
import re
from pathlib import Path

# Project paths
RAW_PATH = Path("data/raw/reviews_raw.csv")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load raw data
df = pd.read_csv(RAW_PATH)

print("Original records:", len(df))

# 2. Remove duplicate review IDs
df = df.drop_duplicates(subset=["app", "review_id"]).copy()

print("After deduplication:", len(df))

# 3. Fill missing app versions
df["app_version"] = df["app_version"].fillna("unknown")

# 4. Standardise dates and add year_month
df["review_date"] = pd.to_datetime(
    df["review_date"], errors="coerce", utc=True
)

df["year_month"] = df["review_date"].dt.strftime("%Y-%m")

# 5. Identify descriptive reviews
def has_three_words(text):
    if pd.isna(text):
        return False

    words = re.findall(r"\b[\w]+\b", str(text), flags=re.UNICODE)
    return len(words) >= 3

df["suitable_for_themes"] = df["review_text"].apply(
    has_three_words
)

# 6. Save cleaned master dataset
df.to_csv(
    PROCESSED_DIR / "reviews_cleaned.csv",
    index=False,
    encoding="utf-8-sig"
)

# 7. Create separate theme analysis dataset
theme_df = df[df["suitable_for_themes"]].copy()

theme_df.to_csv(
    PROCESSED_DIR / "reviews_for_themes.csv",
    index=False,
    encoding="utf-8-sig"
)

# 8. Report
print("\nCleaning summary:")
print("Cleaned master records:", len(df))
print("Suitable for theme analysis:", len(theme_df))
print("Excluded from theme analysis:", len(df) - len(theme_df))

print("\nRecords by app:")
print(df.groupby("app").size())

print("\nTheme analysis records by app:")
print(theme_df.groupby("app").size())

print("\nMissing values:")
print(df.isnull().sum())
