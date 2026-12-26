"""Loss curves of a made-up training. Run: uv run loss.py"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
plt.style.use(HERE / "course.mplstyle")

# These numbers are made up, but real curves often look like this
rng = np.random.default_rng(3)
epochs = np.arange(1, 41)
training = 2.2 * np.exp(-epochs / 9) + 0.08 + rng.normal(0, 0.02, size=40)
new_data = 2.1 * np.exp(-epochs / 7) + 0.45 + 0.012 * epochs + rng.normal(0, 0.025, size=40)
best = epochs[new_data.argmin()]
print("best epoch:", best)

fig, ax = plt.subplots(figsize=(7.5, 3.75))
ax.plot(epochs, training, label="training data")
ax.plot(epochs, new_data, label="new data")
ax.axvline(best, color="C2", linestyle="--", label=f"best: epoch {best}")
ax.set_title("The model starts to learn by heart")
ax.set_xlabel("Epoch")
ax.set_ylabel("Loss")
ax.legend()
fig.savefig(OUT / "loss.png")
