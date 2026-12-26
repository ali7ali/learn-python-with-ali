"""Choose the next word, a little by chance. Run: uv run next_word.py"""

import numpy as np

words = np.array(["mat", "sofa", "moon"])  # "The cat sat on the ..."
scores = np.array([3.0, 2.0, 0.0])


def chances(scores, temperature):
    powers = np.exp(scores / temperature)
    return powers / powers.sum()


rng = np.random.default_rng(1)
for temperature in [0.2, 1.0, 3.0]:
    p = chances(scores, temperature)
    print(temperature, p.round(2), rng.choice(words, size=6, p=p))
