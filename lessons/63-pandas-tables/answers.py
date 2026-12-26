"""Lesson 63: answers to the tasks. Try first."""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
orders = pd.read_csv(HERE / "data" / "orders.csv", parse_dates=["day"])

# Task 1: all the coffee orders with a rating
print(orders[(orders["drink"] == "coffee") & orders["stars"].notna()][["order", "stars"]])

# Task 2: the day of the week
orders["weekday"] = orders["day"].dt.day_name()
print(orders["weekday"].value_counts().head(2))

# Task 3: clean, save, and load again
orders["city"] = orders["city"].str.strip().str.title()
orders.to_csv(OUT / "clean.csv", index=False)
print(pd.read_csv(OUT / "clean.csv").shape)
