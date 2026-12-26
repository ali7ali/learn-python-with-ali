"""Project 2: a text generator that only counts. Run: uv run generate.py"""

import random
from collections import Counter, defaultdict

NAMES = """
adam alina amina amir anna anton ben carla clara daniel dina elena elias elina emil emma
fatima felix hana hanna hassan ida jana jonas julia karim karin lara lea lena leon lina
linus maja malik maria marina mario marta maya mila mina mira nadia nina nora olivia omar
oscar paul rami rana rosa salma samir sara selma simon sofia tara tina valentin yara zara
""".split()

# 1. Count which letter follows which. A dot marks the start and the end.
counts = defaultdict(Counter)
for name in NAMES:
    letters = "." + name + "."
    for first, second in zip(letters, letters[1:]):
        counts[first][second] += 1

# 2. Write new names, one letter after the other
random.seed(13)  # the same luck every time. Remove this line for new names.
made = []
for _ in range(8):
    letter = "."
    name = ""
    while True:
        row = counts[letter]
        letter = random.choices(list(row), weights=list(row.values()))[0]
        if letter == ".":
            break
        name += letter
    made.append(name)
print(made)

# 3. Which names are really new?
new = [name for name in made if name not in NAMES]
print(f"{len(new)} of {len(made)} are new")
