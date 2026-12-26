"""How likely is it that two people have the same birthday? Run: uv run birthday.py"""

import numpy as np

rng = np.random.default_rng(0)


def same_birthday(people: int, tries: int = 100_000) -> float:
    """Play it many times, and count."""
    days = rng.integers(0, 365, size=(tries, people))
    days.sort(axis=1)  # equal days now stand side by side
    found = (days[:, 1:] == days[:, :-1]).any(axis=1)
    return found.mean()


if __name__ == "__main__":
    for people in [10, 23, 40, 60]:
        print(people, round(same_birthday(people), 2))
