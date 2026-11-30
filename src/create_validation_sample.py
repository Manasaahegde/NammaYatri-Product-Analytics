
import ast
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "reviews_theme_baseline.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "validation_sample_blind.csv"
)

PRIVATE_KEY_FILE = (
    PROJECT_ROOT / "data" / "processed" / "validation_sample_key_private.csv"
)

RANDOM_SEED = 42
SAMPLE_PER_THEME = 12
UNCLASSIFIED_SAMPLE = 20


def parse_themes(value):
    if pd.isna(value):
        return []

    try:
        result = ast.literal_eval(str(value))
        return result if isinstance(result, list) else []
    except (ValueError, SyntaxError):
        return []


def balanced_sample(group, sample_size):
    """Sample across available app and rating combinations."""

    groups = []

    for _, subgroup in group.groupby(["app", "rating"]):
        shuffled = subgroup.sample(
            frac=1,
            random_state=RANDOM_SEED
        )
        groups.append(shuffled)

    selected = []

    # Round-robin sampling helps cover different apps and ratings.
    while len(selected) < sample_size:
        added = False

        for subgroup in groups:
            if not subgroup.empty and len(selected) < sample_size:
                selected.append(subgroup.iloc[0])
                subgroup.drop(subgroup.index[0], inplace=True)
                added = True

        if not added:
            break

    if not selected:
        return group.iloc[0:0]

    return pd.DataFrame(selected)


def main():
    df = pd.read_csv(INPUT_FILE)

    # Work only with eligible reviews.
    df = df[df["suitable_for_themes"] == True].copy()

    df["matched_themes"] = df["matched_themes"].apply(parse_themes)

    themes = [
        "driver_behaviour",
        "cancellations",
        "pricing",
        "customer_support",
        "app_usability",
        "payments",
        "positive_experience"
    ]

    samples = []

    # Sample reviews for each predicted theme.
    for theme in themes:
        theme_pool = df[
            df["matched_themes"].apply(lambda x: theme in x)
        ]

        sample = balanced_sample(
            theme_pool,
            min(SAMPLE_PER_THEME, len(theme_pool))
        )

        samples.append(sample)

        print(
            f"{theme}: selected {len(sample)} "
            f"from {len(theme_pool)} available"
        )

    # Sample unclassified reviews to investigate missed themes.
    unclassified_pool = df[df["matched_themes"].apply(len) == 0]

    unclassified_sample = balanced_sample(
        unclassified_pool,
        min(UNCLASSIFIED_SAMPLE, len(unclassified_pool))
    )

    samples.append(unclassified_sample)

    # Combine and remove any accidental duplicate review IDs.
    validation = pd.concat(samples, ignore_index=True)
    validation = validation.drop_duplicates(
        subset=["app", "review_id"]
    )

    # Keep predictions in a separate private file.
    private_key = validation[
        ["app", "review_id", "matched_themes"]
    ].copy()

    private_key.to_csv(PRIVATE_KEY_FILE, index=False)

    # Create a blind file without classifier predictions.
    blind = validation[
        ["app", "review_id", "rating", "review_date", "review_text"]
    ].copy()

    blind["manual_themes"] = ""

    # Shuffle the rows so themes are not grouped together.
    blind = blind.sample(
        frac=1,
        random_state=RANDOM_SEED
    ).reset_index(drop=True)

    blind.to_csv(OUTPUT_FILE, index=False)

    print("\nValidation sample created!")
    print(f"Total selected: {len(blind)}")
    print(f"Saved blind sample: {OUTPUT_FILE}")
    print(f"Saved private key: {PRIVATE_KEY_FILE}")


if __name__ == "__main__":
    main()
