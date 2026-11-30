import pandas as pd

df = pd.read_csv("data/processed/validation_sample_blind.csv")

print("Total rows:", len(df))
print("Unique review IDs:", df["review_id"].nunique())
print("\nReviews by app:")
print(df["app"].value_counts())

print("\nDuplicate review IDs:")
print(df[df.duplicated("review_id", keep=False)][["app", "review_id"]])