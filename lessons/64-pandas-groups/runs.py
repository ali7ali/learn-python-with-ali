"""Which model is really better? Run: uv run runs.py"""

from pathlib import Path

import pandas as pd

runs = pd.read_csv(Path(__file__).parent / "data" / "runs.csv")
print(runs[runs["seed"] == 1])

table = runs.groupby("model")["accuracy"].agg(["mean", "std", "min", "max", "count"])
print(table.round(1))
