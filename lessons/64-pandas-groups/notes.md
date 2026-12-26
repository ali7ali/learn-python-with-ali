## 1. The question

The orders are in one table, the prices are in another. How much money does each city bring?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Group | Split, calculate, put together |
| 2. agg | Several results at once |
| 3. Join | Two tables become one |
| 4. Check | Did we lose something? |
| 5. Reshape | Long or wide |
| 6. Polars | The same ideas, very fast |

## 3. Groups

```python
orders.groupby("city")["cups"].sum()

orders.groupby("city").agg(
    orders=("order", "count"),
    cups=("cups", "sum"),
    largest=("cups", "max"),
)
```

| City | orders | cups | largest |
| --- | --- | --- | --- |
| Berlin | 2 | 2 | 1 |
| Cairo | 2 | 5 | 4 |
| Dubai | 4 | 9 | 3 |

## 4. Join, and check it

```python
full = orders.merge(drinks, on="drink", how="left", validate="many_to_one")
full["total"] = full["cups"] * full["price"]
assert len(full) == len(orders)
```

| `how` | Which rows stay? |
| --- | --- |
| `"inner"` (the default) | Only rows with a partner in both tables |
| `"left"` | All rows of the left table |
| `"outer"` | All rows of both tables |

With `indicator=True`, a new column says where each row comes from.

## 5. Long and wide

| Form | Good for | Code |
| --- | --- | --- |
| Long: one row for each fact | Programs | `melt` |
| Wide: one column for each drink | People and reports | `pivot_table` |

## 6. Polars

```python
import polars as pl

result = (
    pl.scan_csv("data/orders.csv")
    .join(pl.scan_csv("data/drinks.csv"), on="drink")
    .group_by("city")
    .agg(total=(pl.col("cups") * pl.col("price")).sum())
    .sort("total", descending=True)
    .collect()
)
```

`scan_csv` only makes a plan. `collect` starts the work.

**In AI:** train each model with several seeds, then `groupby("model")` with the mean and the standard deviation. One run can be lucky.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| A join without a check | `validate="many_to_one"` |
| Rows are lost with `inner` | `how="left"`, then look for holes |
| Compare the best run only | `agg(["mean", "std"])` |
| Trust the mean of a very small group | Show `count`, too |

## 8. Your turn

1. How many cups on each day?
2. Which drink brings the most money?
3. Which part of its city is each order?

## 9. Check yourself

1. A drink is in the price table twice. What happens with a normal join?
2. What is the difference between `agg("sum")` and `transform("sum")`?
3. Model A: 85, 79, 84. Model B: 84, 84, 84. Which one do you take?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Every order with this drink is there twice. 2. `agg` gives one row for each group, `transform` one for every old row. 3. B. The mean is higher, and it's always the same.

## Read more

- [Group by](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [Merge and join](https://pandas.pydata.org/docs/user_guide/merging.html)
- [Polars user guide](https://docs.pola.rs/)
