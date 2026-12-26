"""The same program after the repair: a dictionary instead of a search in a list.

Run it:     uv run prepare_fast.py
Profile it: uv run python -m cProfile -s tottime prepare_fast.py
"""

import random

dice = random.Random(1)
VOCABULARY = [f"word{i}" for i in range(5000)]
IDS = {word: i for i, word in enumerate(VOCABULARY)}


def load():
    return [" ".join(dice.choices(VOCABULARY, k=20)) + "!" for _ in range(1000)]


def clean(text):
    return text.lower().replace("!", "")


def encode(text):
    return [IDS[word] for word in text.split()]


def main():
    total = 0
    for text in load():
        total += len(encode(clean(text)))
    print(total, "tokens")


if __name__ == "__main__":
    main()
