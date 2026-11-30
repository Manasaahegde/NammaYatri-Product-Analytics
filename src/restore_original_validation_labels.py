
import pandas as pd

FILE = "data/processed/validation_sample_blind.csv"

# Original 94 manually labelled reviews.
# Keys are the first 8 characters of each unique review ID.
labels = {
    # Batch 1
    "99b55fc2": "customer_support;app_usability",
    "db2e6acf": "customer_support;pricing",
    "071a6b9c": "driver_behaviour;payments",
    "5fa41f4f": "positive_experience",
    "7edc0d3f": "driver_behaviour;cancellations",
    "3c1e52dc": "positive_experience",
    "68dcb57e": "pickup_reliability",
    "e6240101": "positive_experience",
    "e2848b70": "pricing;driver_behaviour",
    "7e981d2d": "app_usability",
    "f569950a": "positive_experience",
    "3d2b6c09": "customer_support;pricing",
    "41eca21a": "app_usability",
    "8539ef9a": "pricing;customer_support",
    "69e746aa": "cancellations",

    # Batch 2
    "8d680198": "driver_behaviour;pricing",
    "6ee150a2": "cancellations",
    "c5618ebd": "pricing",
    "ab5c772e": "app_usability",
    "fdf792a9": "pricing",
    "63973b5d": "cancellations;positive_experience",
    "fb6168eb": "positive_experience",
    "12af284a": "pricing",
    "437a354e": "pricing",
    "4456e372": "app_usability;positive_experience",
    "2bfd538c": "driver_behaviour;pricing",
    "f83479ec": "pricing;positive_experience",
    "8bd8e65d": "cancellations",
    "c35652d4": "pricing;driver_behaviour",
    "f432a129": "positive_experience",

    # Batch 3
    "49f5e0e2": "driver_behaviour;pricing",
    "e4eda7ad": "positive_experience",
    "a0056a9e": "pickup_reliability",
    "4fabd99a": "app_usability;pickup_reliability",
    "be59ebdf": "payments",
    "5255e27a": "cancellations",
    "a624dff4": "app_usability",
    "ee07e43f": "pricing",
    "943d40e2": "pickup_reliability;cancellations",
    "8ae74869": "positive_experience",
    "b1712f40": "pricing;pickup_reliability",
    "6b72725e": "cancellations;pickup_reliability",
    "ec6169d9": "app_usability;customer_support",
    "c03291e3": "positive_experience;pricing",

    # Batch 4
    "a7474847": "customer_support;payments",
    "d065aee6": "cancellations;pickup_reliability",
    "37bc8570": "pricing",
    "b6089fe1": "driver_behaviour;pricing",
    "c2fa8d66": "positive_experience",
    "5eb963a4": "customer_support",
    "1124dfc0": "driver_behaviour;pricing",
    "c671b2f9": "positive_experience",
    "305ab752": "positive_experience",
    "915d37fd": "app_usability",
    "9e7d355c": "positive_experience;app_usability",
    "d9c613fb": "positive_experience",
    "eb616fb8": "payments",
    "99c7e142": "positive_experience",
    "61e0a2ac": "payments",

    # Batch 5
    "c138ee16": "app_usability;customer_support",
    "e39be0e9": "app_usability",
    "2caac691": "pickup_reliability",
    "26b0f19e": "app_usability",
    "2ac34d9b": "positive_experience",
    "fadfb4fb": "app_usability",
    "12f599be": "app_usability",
    "b20f03c9": "app_usability",
    "dfd40668": "customer_support",
    "e4ee7014": "payments;customer_support",
    "79f1bf2d": "pricing;customer_support",
    "37545a87": "driver_behaviour",
    "0b1d82c6": "pricing;customer_support",
    "7d6b0df8": "pricing;driver_behaviour",
    "8bb79d61": "positive_experience",

    # Batch 6
    "d416dd7f": "cancellations;pickup_reliability",
    "79c81c14": "driver_behaviour;customer_support",
    "edbe73b2": "pickup_reliability",
    "406a47e2": "payments;customer_support",
    "67b9a4a4": "pricing",
    "f65c894d": "pricing;customer_support",
    "09e036dd": "app_usability",
    "6e900a0f": "pickup_reliability;pricing",
    "445220f1": "pricing",
    "a02993ed": "driver_behaviour;pricing",
    "e368b549": "pricing;pickup_reliability",
    "7ec01b2c": "pricing",
    "2a6d83ad": "pickup_reliability",
    "4fc2ecc7": "positive_experience",
    "e958d14b": "pricing;driver_behaviour",
    "1f8e246c": "payments;customer_support",
    "5a339492": "pickup_reliability",
    "18c8a82f": "pricing;app_usability",
    "22d77ee7": "unclear",
    "3d1f3aeb": "app_usability;pricing",
}

df = pd.read_csv(FILE, dtype={"manual_themes": "string"})

if len(labels) != 94:
    raise ValueError(f"Expected 94 labels, found {len(labels)}")

# Confirm every prefix matches exactly one review.
for prefix in labels:
    matches = df.index[
        df["review_id"].astype(str).str.startswith(prefix)
    ]

    if len(matches) != 1:
        raise ValueError(
            f"{prefix}: expected exactly 1 matching review, found {len(matches)}"
        )

    index = matches[0]
    existing = df.at[index, "manual_themes"]

    # Never overwrite a different existing label.
    if pd.notna(existing) and str(existing).strip():
        if str(existing).strip() != labels[prefix]:
            raise ValueError(
                f"Conflicting label for {prefix}: {existing}"
            )

# Apply labels only after all checks pass.
for prefix, theme in labels.items():
    index = df.index[
        df["review_id"].astype(str).str.startswith(prefix)
    ][0]
    df.at[index, "manual_themes"] = theme

df.to_csv(FILE, index=False)

print("Original labels restored:", len(labels))
print("Total reviews:", len(df))
print("Total labelled reviews:", df["manual_themes"].notna().sum())
print("Unlabelled reviews:", df["manual_themes"].isna().sum())
print("\nLabels by app:")
print(df.groupby("app")["manual_themes"].apply(
    lambda x: x.notna().sum()
))
