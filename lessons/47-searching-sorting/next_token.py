"""Choose the next token of a language model with top k. Run: uv run next_token.py"""

import random
from bisect import bisect_left
from itertools import accumulate

# "The cat sat on the ..."
probabilities = {"mat": 0.42, "sofa": 0.21, "moon": 0.02, "floor": 0.17, "car": 0.08, "idea": 0.10}


def top_k(probabilities, k):
    ranked = sorted(probabilities, key=probabilities.get, reverse=True)
    return ranked[:k]


best = top_k(probabilities, k=3)
print(best)

# Draw one of them: 0 to 0.42 is mat, up to 0.63 is sofa, up to 0.80 is floor
borders = list(accumulate(probabilities[token] for token in best))
print([round(border, 2) for border in borders])

dice = random.Random(1)
for _ in range(5):
    point = dice.random() * borders[-1]
    print(f"{point:.2f} {best[bisect_left(borders, point)]}")
