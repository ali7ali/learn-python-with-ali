"""Project 2: answers to the tasks. Try first."""

import random
from collections import Counter, defaultdict

CITIES = """
amsterdam ankara athens barcelona beirut berlin bremen cairo dakar damascus delhi doha dortmund
dresden dubai geneva hamburg hanoi havana helsinki istanbul jakarta karachi lagos lima lisbon
london madrid malaga manama marseille milan montreal moscow munich nairobi osaka oslo palermo
paris porto prague riga rome salamanca santiago seoul tallinn tehran tokyo toronto tunis turin
valencia venice verona vienna warsaw zagreb
""".split()

# Task 1: other training data. Cities, and not names.
counts = defaultdict(Counter)
for city in CITIES:
    letters = "." + city + "."
    for first, second in zip(letters, letters[1:]):
        counts[first][second] += 1

# Task 2: every city starts with m. Task 3: keep only 4 to 9 letters, and only new ones.
random.seed(1)
made = []
while len(made) < 6:
    name = "m"
    while True:
        row = counts[name[-1]]
        letter = random.choices(list(row), weights=list(row.values()))[0]
        if letter == ".":
            break
        name += letter
    if 4 <= len(name) <= 9 and name not in CITIES:
        made.append(name)
print(made)

# Optional 4: remember two letters, and not only one
pairs = defaultdict(Counter)
for city in CITIES:
    letters = ".." + city + "."
    for i in range(len(letters) - 2):
        pairs[letters[i : i + 2]][letters[i + 2]] += 1

random.seed(1)
made = []
while len(made) < 6:
    name = ".."
    while True:
        row = pairs[name[-2:]]
        letter = random.choices(list(row), weights=list(row.values()))[0]
        if letter == ".":
            break
        name += letter
    name = name[2:]
    if name not in CITIES:
        made.append(name)
print(made)
