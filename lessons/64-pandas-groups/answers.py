"""Lesson 64: answers to the tasks. Try first."""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"
orders = pd.read_csv(DATA / "orders.csv", parse_dates=["day"])
drinks = pd.read_csv(DATA / "drinks.csv")

# Task 1: how many cups on each day?
print(orders.groupby("day")["cups"].sum())

# Task 2: which drink brings the most money?
full = orders.merge(drinks, on="drink", how="left")
full["total"] = full["cups"] * full["price"]
print(full.groupby("drink")["total"].sum().sort_values(ascending=False))

# Task 3: each order as a part of its city, in percent
city_cups = orders.groupby("city")["cups"].transform("sum")
orders["percent"] = (orders["cups"] / city_cups * 100).round()
print(orders[["city", "cups", "percent"]].head(3))
