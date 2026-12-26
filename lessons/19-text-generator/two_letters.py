"""Project 2: look back at two letters, and not only one. Run: uv run two_letters.py"""

import random
from collections import Counter, defaultdict

from generate import NAMES

counts = defaultdict(Counter)
for name in NAMES:
    letters = ".." + name + "."
    for i in range(len(letters) - 2):
        counts[letters[i : i + 2]][letters[i + 2]] += 1

random.seed(4)
made = []
for _ in range(4):
    name = ".."
    while True:
        row = counts[name[-2:]]
        letter = random.choices(list(row), weights=list(row.values()))[0]
        if letter == ".":
            break
        name += letter
    made.append(name[2:])
print("Two letters:", made)
