"""The same work with Polars. Run: uv run with_polars.py"""

from pathlib import Path

import polars as pl

DATA = Path(__file__).parent / "data"

result = (
    pl.scan_csv(DATA / "orders.csv")
    .join(pl.scan_csv(DATA / "drinks.csv"), on="drink")
    .group_by("city")
    .agg(total=(pl.col("cups") * pl.col("price")).sum())
    .sort("total", descending=True)
    .collect()
)
print(result)
