
import re
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "reviews_analysis_master.csv"

# Keep the original baseline unchanged for before-and-after comparison.
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "reviews_theme_improved.csv"


THEMES = {
    "driver_behaviour": [
        "rude", "abusive", "harsh", "harshly",
        "rash driving", "reckless driving",
        "bad driver behaviour", "bad driver behavior",
        "driver attitude", "driver behaved",
        "unprofessional", "misbehaved",
        "shouted", "yelled", "threatened",
        "unsafe driving", "driver was rude"
    ],

    "cancellations": [
        "cancel", "cancelled", "canceled",
        "cancellation", "cancellations",
        "cancelling", "driver refused",
        "ride cancelled", "ride canceled"
    ],

    "pricing": [
        "expensive", "overpriced", "costly",
        "unaffordable", "not affordable",
        "high fare", "fare is high", "fare too high",
        "high price", "price is high", "prices are high",
        "cost seems high", "too much fare",
        "extra charge", "charged extra", "charge extra",
        "extra payment", "extra money", "extra cash",
        "demand extra money", "asking extra money",
        "more than shown", "more than app",
        "charged more", "overcharge", "overcharged",
        "higher than other apps", "more expensive",
        "surge", "discount", "fare increased"
    ],

    "customer_support": [
        "customer support", "customer care",
        "support team", "no response",
        "no proper response", "not responding",
        "doesn't respond", "does not respond",
        "no one responded", "no support",
        "no customer support", "no customer care",
        "helpline", "refund not received",
        "poor customer service", "no proper customer care"
    ],

    "app_usability": [
        "app crash", "app crashes",
        "app not working", "not working",
        "map issue", "location issue",
        "location search", "technical issue",
        "booking issue", "login issue",
        "unable to login", "unable to log in",
        "can't login", "cannot login",
        "slow app", "app is slow",
        "not user friendly", "not user-friendly",
        "saved places", "favourite places",
        "favorite places", "search history",
        "location history", "unable to delete",
        "unable to update", "app bug",
        "dark pattern", "buttons accidentally pressed",
        "options missing"
    ],

    "payments": [
        "payment failed", "payment issue",
        "payment problem", "payment not received",
        "transaction failed", "transaction issue",
        "upi", "paid twice", "money deducted",
        "amount deducted", "wallet balance",
        "wallet zero", "refund pending",
        "refund not credited", "refund issue",
        "refund not received"
    ],

    "positive_experience": [
        "easy to use", "good service", "great service",
        "excellent", "smooth ride", "quick booking",
        "good experience", "nice experience",
        "very convenient", "convenient app",
        "convenient to use", "good app", "app is good",
        "excellent app", "helpful app",
        "fair price", "reasonable price",
        "reasonable pricing", "nominal price",
        "budget friendly", "safe journey",
        "safe ride", "polite", "kind drivers",
        "clean vehicle", "clean car", "on time",
        "quick response", "good in service",
        "bahut achcha", "bahut accha",
        "achcha service", "acha service",
        "accha service", "good in service"
    ],

    "pickup_reliability": [
        "no captain", "no captains",
        "no driver", "no drivers",
        "captain not available",
        "driver not available",
        "drivers not available",
        "driver availability",
        "captain availability",
        "not getting a driver",
        "no one accepts",
        "not accepting rides",
        "waiting for driver",
        "waited for driver",
        "driver didn't arrive",
        "driver did not arrive",
        "driver does not arrive",
        "drivers never arrive",
        "driver never arrived",
        "not picked up",
        "pickup delayed", "late pickup",
        "long wait", "long waiting time",
        "waited 45 min", "waited for 45",
        "ride confirmation after",
        "rejected by drivers",
        "multiple rejections"
    ]
}


def normalize_text(review):
    if pd.isna(review):
        return ""

    text = str(review).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def contains_any(text, keywords):
    for keyword in keywords:
        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, text):
            return True

    return False


def classify_review(review):
    text = normalize_text(review)

    if not text:
        return []

    matched_themes = []

    for theme, keywords in THEMES.items():

        if not contains_any(text, keywords):
            continue

        # Avoid treating praise about price as a pricing complaint.
        if theme == "pricing":
            positive_price_phrases = [
                "fair price", "reasonable price",
                "reasonable pricing", "nominal price",
                "budget friendly"
            ]

            if contains_any(text, positive_price_phrases):
                continue

        # Avoid treating "no complaints" as a support complaint.
        if theme == "customer_support":
            if contains_any(text, ["no complaints", "no complaint"]):
                continue

        matched_themes.append(theme)

    return matched_themes


def main():
    df = pd.read_csv(INPUT_FILE)

    df = df[df["suitable_for_themes"] == True].copy()

    df["matched_themes"] = df["review_text"].apply(classify_review)

    df["theme_count"] = df["matched_themes"].apply(len)

    df["classification_status"] = df["theme_count"].apply(
        lambda count: "classified" if count > 0 else "unclassified"
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("Improved rule-based classification completed!")
    print(f"Total eligible reviews: {len(df)}")
    print(f"Classified reviews: {(df['theme_count'] > 0).sum()}")
    print(f"Unclassified reviews: {(df['theme_count'] == 0).sum()}")

    print("\nTheme frequency:")

    theme_counts = (
        df.explode("matched_themes")["matched_themes"]
        .value_counts()
    )

    print(theme_counts)

    print(f"\nSaved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
