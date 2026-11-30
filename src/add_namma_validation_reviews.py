
import pandas as pd

BASELINE_FILE = "data/processed/reviews_theme_baseline.csv"
BLIND_FILE = "data/processed/validation_sample_blind.csv"
KEY_FILE = "data/processed/validation_sample_key_private.csv"

# Read existing files
baseline = pd.read_csv(BASELINE_FILE)
blind = pd.read_csv(BLIND_FILE)
key = pd.read_csv(KEY_FILE)

# Keep eligible Namma Yatri reviews only
namma = baseline[
    (baseline["app"] == "Namma Yatri") &
    (baseline["suitable_for_themes"] == True)
].copy()

# Exclude reviews already selected
existing_ids = set(blind["review_id"])
namma = namma[~namma["review_id"].isin(existing_ids)]

# Select 30 additional reviews
additional = namma.sample(n=30, random_state=43)

# Create blind review rows
new_blind = additional[
    ["app", "review_id", "rating", "review_date", "review_text"]
].copy()

new_blind["manual_themes"] = ""

# Create corresponding private prediction key
new_key = additional[
    ["app", "review_id", "matched_themes"]
].copy()

# Append without replacing existing data
blind = pd.concat([blind, new_blind], ignore_index=True)
key = pd.concat([key, new_key], ignore_index=True)

blind.to_csv(BLIND_FILE, index=False)
key.to_csv(KEY_FILE, index=False)

print("Additional Namma Yatri reviews:", len(new_blind))
print("\nUpdated sample:")
print(blind["app"].value_counts())
print("\nTotal reviews:", len(blind))
print("Unique review IDs:", blind["review_id"].nunique())
