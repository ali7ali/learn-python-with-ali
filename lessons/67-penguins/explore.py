"""Project 5: can we tell the species of a penguin from its bill? Run: uv run explore.py

The notebook penguins.ipynb does the same, step by step.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
plt.style.use(HERE / "course.mplstyle")

# Step 1: load and look
raw = pd.read_csv(HERE / "data" / "penguins.csv")
print(raw.shape)
print(raw["species"].value_counts())
print(raw.isna().sum())

# Step 2: clean. No bill, no answer
penguins = raw.dropna(subset=["bill_length_mm", "bill_depth_mm"])
penguins = penguins.rename(columns={"bill_length_mm": "length", "bill_depth_mm": "depth"})
print(len(raw), len(penguins))
assert penguins["length"].between(20, 80).all()
assert not penguins.duplicated().any()

# Step 3: a table
print(penguins.groupby("species")[["length", "depth"]].mean().round(1))

# Step 4: one chart with everybody. Is a longer bill also deeper?
print(round(penguins["length"].corr(penguins["depth"]), 2))
fig, ax = plt.subplots()
ax.scatter(penguins["length"], penguins["depth"], s=25)
slope, start = np.polyfit(penguins["length"], penguins["depth"], 1)
ends = np.array([32, 60])
ax.plot(ends, slope * ends + start, color="C3")
ax.set_xlabel("Bill length (mm)")
ax.set_ylabel("Bill depth (mm)")
fig.savefig(OUT / "all.png")

# Step 5: the same chart, but with a color for each species
fig, ax = plt.subplots()
for species, group in penguins.groupby("species"):
    points = ax.scatter(group["length"], group["depth"], s=25, label=species)
    slope, start = np.polyfit(group["length"], group["depth"], 1)
    ends = np.array([group["length"].min(), group["length"].max()])
    ax.plot(ends, slope * ends + start, color=points.get_facecolor()[0])
    print(species, round(group["length"].corr(group["depth"]), 2))
ax.set_xlabel("Bill length (mm)")
ax.set_ylabel("Bill depth (mm)")
fig.legend(loc="outside upper center", ncols=3)
fig.savefig(OUT / "species.png")


# Step 6: a rule, made by hand. One part to find the borders, the other only for the test.
# In a real project, put the test part away before you draw the first chart
def guess(length: float, depth: float) -> str:
    if length < 43:
        return "Adelie"
    return "Gentoo" if depth < 17 else "Chinstrap"


look = penguins.sample(frac=0.7, random_state=0)
test = penguins.drop(look.index)
for name, part in [("look", look), ("test", test)]:
    guesses = [guess(row.length, row.depth) for row in part.itertuples()]
    right = (part["species"] == guesses).mean()
    print(name, len(part), f"{right:.1%}")

always = (test["species"] == "Adelie").mean()
print(f"always Adelie: {always:.1%}")
