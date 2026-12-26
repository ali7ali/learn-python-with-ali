"""Lesson 63: tables with pandas. Run: uv run lesson.py"""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent

# Step 1: load, and look
orders = pd.read_csv(HERE / "data" / "orders.csv", parse_dates=["day"])
print(orders.head(3))
print(orders.shape)
orders.info()

# Step 2: select columns and rows
print(orders["cups"].sum())
print(orders[["drink", "cups"]].head(2))
print(orders.loc[0, "drink"], orders.iloc[-1]["drink"])

# Step 3: filter
print(orders[orders["cups"] > 2])
print(orders[(orders["cups"] == 1) & (orders["drink"] == "coffee")])
print(orders["drink"].value_counts())

# Step 4: text, clean it
orders["city"] = orders["city"].str.strip().str.title()
orders["drink"] = orders["drink"].str.lower()
print(orders["city"].unique())
print(orders["drink"].dtype)

# Step 5: missing values
print(orders.isna().sum())
print(orders["stars"].mean())
orders["city"] = orders["city"].fillna("unknown")
known = orders.dropna(subset=["stars"])
print(len(orders), len(known))

# Step 6: new columns, and safe changes
price = {"tea": 2.0, "coffee": 3.5, "juice": 4.0}
orders["price"] = orders["drink"].map(price)
orders["total"] = orders["cups"] * orders["price"]
orders.loc[orders["cups"] >= 3, "total"] *= 0.9
print(orders[["drink", "cups", "total"]].sort_values("total", ascending=False).head(3))
