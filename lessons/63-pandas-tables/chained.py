"""Two pairs of brackets change nothing. Run: uv run chained.py"""

import warnings

import pandas as pd

warnings.simplefilter("always")
table = pd.DataFrame({"drink": ["tea", "coffee"], "cups": [2, 1]})

with warnings.catch_warnings(record=True) as caught:
    table["cups"][0] = 100
print(table["cups"].tolist())
print([warning.category.__name__ for warning in caught])

table.loc[0, "cups"] = 100
print(table["cups"].tolist())

part = table[["cups"]]
part.loc[1, "cups"] = -1
print(table["cups"].tolist())
