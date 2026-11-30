import pandas as pd

df = pd.read_csv(
    "data/processed/validation_sample_blind.csv"
)

# The additional 30 reviews were appended at the end
new_reviews = df.tail(30)

pd.set_option("display.max_colwidth", None)
pd.set_option("display.width", 250)

print(
    new_reviews[
        ["app", "review_id", "rating", "review_text"]
    ].to_string(index=False)
)