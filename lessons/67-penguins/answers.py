"""Project 5: answers to the tasks. Try first."""

from pathlib import Path

import pandas as pd

penguins = pd.read_csv(Path(__file__).parent / "data" / "penguins.csv")

# Task 1: how heavy are males and females of each species?
print(penguins.pivot_table(index="species", columns="sex", values="body_mass_g").round())

# Task 2: does a heavier penguin have a longer flipper? Look at everybody, and at each species
print(round(penguins["flipper_length_mm"].corr(penguins["body_mass_g"]), 2))
for species, group in penguins.groupby("species"):
    print(species, round(group["flipper_length_mm"].corr(group["body_mass_g"]), 2))

# Task 3: which species live on which island?
print(pd.crosstab(penguins["species"], penguins["island"]))
