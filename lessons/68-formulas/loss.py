"""Cross-entropy: the loss of every language model. Run: uv run loss.py"""

import numpy as np

# Three texts, and the chances of four possible next words
p = np.array(
    [
        [0.70, 0.10, 0.10, 0.10],
        [0.25, 0.25, 0.25, 0.25],
        [0.05, 0.05, 0.85, 0.05],
    ]
)
y = np.array([0, 3, 2])  # the right next word of each text
n = len(y)

total = 0.0
for i in range(n):
    total += np.log(p[i, y[i]])
print(round(-total / n, 4))

print(np.round(-np.log(p[np.arange(n), y]).mean(), 4))
print(np.round(-np.log(p[np.arange(n), y]), 2))
