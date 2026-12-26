"""Look at your data before you train. Run: uv run training_data.py"""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
reviews = pd.read_csv(HERE / "data" / "reviews.csv")

print(reviews["text"].isna().sum(), "without text")
reviews = reviews.dropna(subset=["text"])

reviews["label"] = reviews["label"].str.lower()
print(reviews.duplicated().sum(), "twice")
reviews = reviews.drop_duplicates()

reviews["words"] = reviews["text"].str.split().str.len()
print(reviews[["text", "words"]].sort_values("words"))
print(reviews["label"].value_counts(normalize=True))
