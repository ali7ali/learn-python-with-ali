"""Lesson 64: group, join and reshape. Run: uv run lesson.py"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"
orders = pd.read_csv(DATA / "orders.csv", parse_dates=["day"])
drinks = pd.read_csv(DATA / "drinks.csv")

# Step 1: split into groups, calculate, put together
print(orders.groupby("city")["cups"].sum())

# Step 2: several results, with names
print(
    orders.groupby("city").agg(
        orders=("order", "count"),
        cups=("cups", "sum"),
        largest=("cups", "max"),
    )
)

# Step 3: join two tables
full = orders.merge(drinks, on="drink", how="left", validate="many_to_one")
full["total"] = full["cups"] * full["price"]
print(full[["order", "drink", "cups", "price", "total"]].head(3))
print(len(orders), len(full))

# Step 4: which rows find no partner?
check = drinks.merge(orders, on="drink", how="left", indicator=True)
print(check[check["_merge"] == "left_only"][["drink", "_merge"]])

# Step 5: reshape. One row for each city, one column for each drink
wide = full.pivot_table(index="city", columns="drink", values="total", aggfunc="sum", fill_value=0)
print(wide)
print(wide.reset_index().melt(id_vars="city", value_name="total").head(3))
