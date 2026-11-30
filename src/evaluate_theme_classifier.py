
import ast
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

BLIND_FILE = PROJECT_ROOT / "data/processed/validation_sample_blind.csv"
KEY_FILE = PROJECT_ROOT / "data/processed/validation_sample_key_improved_private.csv"

REPORT_FILE = PROJECT_ROOT / "reports/classifier_validation_report.txt"
MISTAKES_FILE = PROJECT_ROOT / "reports/classifier_validation_mistakes.csv"

# Read the two files
manual_df = pd.read_csv(BLIND_FILE, dtype={"manual_themes": "string"})
prediction_df = pd.read_csv(KEY_FILE)

# Parse the original predicted themes stored as Python-list text
def parse_predictions(value):
    if pd.isna(value) or str(value).strip() == "":
        return set()

    parsed = ast.literal_eval(str(value))
    return set(parsed)


# Parse manually assigned themes separated by semicolons
def parse_manual(value):
    if pd.isna(value) or str(value).strip() == "":
        return set()

    themes = {
        theme.strip()
        for theme in str(value).split(";")
        if theme.strip()
    }

    # "unclear" means no interpretable theme
    themes.discard("unclear")
    return themes


manual_df["manual_set"] = manual_df["manual_themes"].apply(parse_manual)
prediction_df["predicted_set"] = (
    prediction_df["matched_themes"].apply(parse_predictions)
)

# Match using unique review IDs
df = manual_df.merge(
    prediction_df[["review_id", "predicted_set"]],
    on="review_id",
    how="inner",
    validate="one_to_one"
)

if len(df) != len(manual_df):
    raise ValueError(
        f"Only {len(df)} of {len(manual_df)} manual reviews matched predictions."
    )

if df["manual_themes"].isna().any():
    raise ValueError("Some reviews do not have manual labels.")

# All themes appearing in either manual labels or predictions
all_themes = sorted(
    set().union(*df["manual_set"]) |
    set().union(*df["predicted_set"])
)

results = []

for theme in all_themes:
    tp = sum(
        theme in manual and theme in predicted
        for manual, predicted in zip(df["manual_set"], df["predicted_set"])
    )

    fp = sum(
        theme not in manual and theme in predicted
        for manual, predicted in zip(df["manual_set"], df["predicted_set"])
    )

    fn = sum(
        theme in manual and theme not in predicted
        for manual, predicted in zip(df["manual_set"], df["predicted_set"])
    )

    precision = tp / (tp + fp) if (tp + fp) else None
    recall = tp / (tp + fn) if (tp + fn) else None

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision is not None and recall is not None
        and (precision + recall) > 0
        else None
    )

    results.append({
        "theme": theme,
        "manual_support": tp + fn,
        "predicted_support": tp + fp,
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
    })

metrics = pd.DataFrame(results)

# Overall multi-label micro metrics
total_tp = metrics["true_positives"].sum()
total_fp = metrics["false_positives"].sum()
total_fn = metrics["false_negatives"].sum()

micro_precision = total_tp / (total_tp + total_fp) if total_tp + total_fp else 0
micro_recall = total_tp / (total_tp + total_fn) if total_tp + total_fn else 0

micro_f1 = (
    2 * micro_precision * micro_recall / (micro_precision + micro_recall)
    if micro_precision + micro_recall
    else 0
)

# Exact match: every predicted theme must match the manual set
df["exact_match"] = df.apply(
    lambda row: row["manual_set"] == row["predicted_set"],
    axis=1
)

exact_match_rate = df["exact_match"].mean() * 100

# Identify reviews where the prediction differs from manual labels
mistakes = df[~df["exact_match"]].copy()

mistakes["manual_themes"] = mistakes["manual_set"].apply(
    lambda x: ";".join(sorted(x)) if x else "unclear"
)

mistakes["predicted_themes"] = mistakes["predicted_set"].apply(
    lambda x: ";".join(sorted(x)) if x else "unclassified"
)

# Save a review-level error file without reviewer names
mistakes[
    ["app", "review_id", "rating", "review_text",
     "manual_themes", "predicted_themes"]
].to_csv(MISTAKES_FILE, index=False)

# Print results
print("\n===== VALIDATION SAMPLE =====")
print("Matched reviews:", len(df))
print("Namma Yatri:", (df["app"] == "Namma Yatri").sum())
print("Rapido:", (df["app"] == "Rapido").sum())

print("\n===== PER-THEME METRICS =====")
print(metrics.round(3).to_string(index=False))

print("\n===== OVERALL MULTI-LABEL METRICS =====")
print(f"Micro precision: {micro_precision:.3f}")
print(f"Micro recall:    {micro_recall:.3f}")
print(f"Micro F1-score:  {micro_f1:.3f}")
print(f"Exact match:     {exact_match_rate:.2f}%")

print("\n===== CLASSIFICATION AGREEMENT =====")
print("Exact matches:", df["exact_match"].sum())
print("Mismatches:", len(mistakes))

print("\n===== MISTAKE EXAMPLES =====")
if mistakes.empty:
    print("No mismatches found.")
else:
    print(
        mistakes[
            ["app", "review_id", "manual_themes", "predicted_themes"]
        ].head(15).to_string(index=False)
    )

# Save a readable text report
with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("NAMMA YATRI PRODUCT FEEDBACK - CLASSIFIER VALIDATION\n\n")
    file.write(f"Matched reviews: {len(df)}\n")
    file.write(f"Micro precision: {micro_precision:.3f}\n")
    file.write(f"Micro recall: {micro_recall:.3f}\n")
    file.write(f"Micro F1-score: {micro_f1:.3f}\n")
    file.write(f"Exact match: {exact_match_rate:.2f}%\n\n")
    file.write("PER-THEME METRICS\n")
    file.write(metrics.round(3).to_string(index=False))

print("\nSaved report:", REPORT_FILE)
print("Saved mistake examples:", MISTAKES_FILE)
