
import pandas as pd

FILE = "data/processed/validation_sample_blind.csv"

labels = {
    "a4e4855a": "positive_experience",
    "aa111572": "positive_experience",
    "bf4431a1": "app_usability",
    "09e53268": "pickup_reliability",
    "f29f424a": "app_usability;customer_support",
    "651b3b76": "pickup_reliability",
    "2dc1ecb8": "positive_experience",
    "09229b2a": "positive_experience",
    "6e7ab3e0": "positive_experience",
    "ff298823": "positive_experience",
    "2cb6ba50": "positive_experience",
    "c98a6e0b": "pickup_reliability",
    "41dc9bb2": "pricing;customer_support",
    "0050ac40": "positive_experience",
    "50518c18": "pricing;cancellations",
}

df = pd.read_csv(FILE, dtype={"manual_themes": "string"})

for prefix, theme in labels.items():
    matches = df.index[
        df["review_id"].astype(str).str.startswith(prefix)
    ]

    if len(matches) != 1:
        raise ValueError(f"Review ID {prefix} matched {len(matches)} rows.")

    index = matches[0]
    existing = df.at[index, "manual_themes"]

    if pd.notna(existing) and str(existing).strip():
        raise ValueError(f"Review {prefix} is already labelled: {existing}")

for prefix, theme in labels.items():
    index = df.index[
        df["review_id"].astype(str).str.startswith(prefix)
    ][0]
    df.at[index, "manual_themes"] = theme

df.to_csv(FILE, index=False)

print("Successfully saved 15 remaining labels!")
print("Total reviews:", len(df))
print("Labelled reviews:", df["manual_themes"].notna().sum())
print("Unlabelled reviews:", df["manual_themes"].isna().sum())
print("\nLabels by app:")
print(df.groupby("app")["manual_themes"].apply(
    lambda x: x.notna().sum()
))
