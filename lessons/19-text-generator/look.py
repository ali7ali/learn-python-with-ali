"""Project 2: look into the counts, and turn them into chances. Run: uv run look.py"""

from collections import Counter, defaultdict

counts = defaultdict(Counter)
for name in ["mina", "mia", "amir"]:
    letters = "." + name + "."
    for first, second in zip(letters, letters[1:]):
        counts[first][second] += 1

print(counts["m"])
print(counts["i"])

row = counts["a"]
total = sum(row.values())
chances = {letter: count / total for letter, count in row.items()}
print(chances)
