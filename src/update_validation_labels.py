
import pandas as pd

FILE = "data/processed/validation_sample_blind.csv"

# Labels for the 15 additional Namma Yatri reviews
labels = {
    "016a44c3-5c20-4b33-9f1d-96233208b39c": "positive_experience",
    "e05be194-bc54-44aa-9abd-8f2ea507e097": "positive_experience",
    "9b055d56-9e4f-441c-b087-ffd623ccf1b7": "driver_behaviour",
    "494c518b-78d9-4eb1-b474-7d53d62535e9": "positive_experience",
    "f62259a9-27ce-482a-b47a-b9afdea6dc8c": "positive_experience",
    "f9a24b97-84f5-4696-8b15-6a4d16c2b542": "pricing",
    "b5605035-e056-439e-884d-ec615c657a2a": "pickup_reliability;driver_behaviour",
    "5553d29c-2d8b-4e1a-960c-acb38526bd19": "customer_support",
    "b2c3e5a7-32a4-490c-b141-25b691da334a": "unclear",
    "f4ebd699-4e73-49e4-868f-b415eb460f01": "positive_experience",
    "9ad1e414-7b8f-40a0-8954-0905743aafd7": "positive_experience",
    "1596fc49-29f7-4428-8e4e-b073804d07cc": "positive_experience",
    "22e9d8a3-286a-42c4-b529-93533f11bc9b": "app_usability",
    "2dc05ecb-9f4f-48a8-8665-9ad624e42b45": "pricing",
    "d75ac2d5-c25e-4ff2-a571-f4f78970ae47": "positive_experience",
}

df = pd.read_csv(FILE, dtype={"manual_themes": "string"})

# Match reviews using their unique IDs
missing_ids = set(labels) - set(df["review_id"])

if missing_ids:
    raise ValueError(f"Review IDs not found: {missing_ids}")

if "manual_themes" not in df.columns:
    raise ValueError("manual_themes column is missing.")

# Fill only blank labels; don't overwrite existing manual work
for review_id, theme in labels.items():
    index = df.index[df["review_id"] == review_id][0]
    existing = df.at[index, "manual_themes"]

    if pd.notna(existing) and str(existing).strip():
        if str(existing).strip() != theme:
            raise ValueError(
                f"Existing label differs for {review_id}: {existing}"
            )
    else:
        df.at[index, "manual_themes"] = theme

df.to_csv(FILE, index=False)

print("Successfully saved 15 manual labels!")
print("Updated Namma Yatri reviews:", len(labels))
print("Total labelled reviews:", df["manual_themes"].notna().sum())
