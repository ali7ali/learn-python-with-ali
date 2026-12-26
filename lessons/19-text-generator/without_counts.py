"""Project 2: the same without counts. Every letter has the same chance."""

import random

random.seed(13)
letters = "abcdefghijklmnopqrstuvwxyz"
print(["".join(random.choices(letters, k=5)) for _ in range(4)])
