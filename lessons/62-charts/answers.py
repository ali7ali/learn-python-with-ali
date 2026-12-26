"""Lesson 62: answers to the tasks. Try first."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

# Task 1: two lines in one chart
days = np.arange(1, 8)
fig, ax = plt.subplots(layout="constrained")
ax.plot(days, [31, 33, 32, 35, 34, 30, 29], label="Dubai")
ax.plot(days, [12, 14, 13, 11, 15, 16, 14], label="Berlin")
ax.set_xlabel("Day")
ax.set_ylabel("Temperature (°C)")
ax.legend()
fig.savefig(OUT / "answer1.png")
print(len(ax.lines), "lines")

# Task 2: 10,000 throws of two dice. Every sum gets one bar
dice = np.random.default_rng(0).integers(1, 7, size=(10_000, 2)).sum(axis=1)
fig, ax = plt.subplots()
counts, _, _ = ax.hist(dice, bins=np.arange(1.5, 13), rwidth=0.9)
fig.savefig(OUT / "answer2.png")
print(counts.argmax() + 2, "comes most often")

# Task 3: small numbers and large numbers, on a log scale
sizes = np.array([1, 10, 100, 1000])
fig, ax = plt.subplots()
ax.loglog(sizes, sizes**2, marker="o")
fig.savefig(OUT / "answer3.png")
print(ax.get_xscale(), ax.get_yscale())
