
import pandas as pd

FILE = "reports/classifier_validation_mistakes.csv"

df = pd.read_csv(FILE)

pd.set_option("display.max_colwidth", 200)
pd.set_option("display.width", 250)

# Show a small selection of classification mistakes
print(
    df[
        [
            "app",
            "review_id",
            "review_text",
            "manual_themes",
            "predicted_themes"
        ]
    ].head(20).to_string(index=False)
)
