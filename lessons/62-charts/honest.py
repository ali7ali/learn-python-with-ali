"""The same two numbers, and two very different charts. Run: uv run honest.py"""

from pathlib import Path

import matplotlib.pyplot as plt

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
plt.style.use(HERE / "course.mplstyle")

names, right = ["old model", "new model"], [91.0, 92.0]

fig, (left, middle) = plt.subplots(1, 2, figsize=(10, 3.75))
left.bar(names, right)
left.set_ylim(90.5, 92.1)
left.set_title("The axis starts at 90.5")
left.set_ylabel("Right answers (%)")

middle.bar(names, right)
middle.set_ylim(0, 100)
middle.set_title("The axis starts at 0")
fig.savefig(OUT / "honest.png")
