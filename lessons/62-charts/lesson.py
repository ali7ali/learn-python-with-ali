"""Lesson 62: charts with Matplotlib. Run: uv run lesson.py"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
plt.style.use(HERE / "course.mplstyle")  # only the colors

# Step 1: a line, for something that changes over time
days = np.arange(1, 8)
sleep = np.array([7.5, 7, 6, 6.5, 5, 9, 9.5])
fig, ax = plt.subplots()
ax.plot(days, sleep, marker="o")
fig.savefig(OUT / "line.png")

# Step 2: points, for two things that belong together
rng = np.random.default_rng(0)
hours = rng.uniform(0, 10, size=60)
points = 40 + 5 * hours + rng.normal(0, 6, size=60)
fig, ax = plt.subplots()
ax.scatter(hours, points)
fig.savefig(OUT / "scatter.png")

# Step 3: bars, to compare a few groups
fig, ax = plt.subplots()
ax.bar(["tea", "coffee", "juice"], [25, 60, 15])
fig.savefig(OUT / "bars.png")

# Step 4: a histogram, to see how numbers are spread
waiting = rng.exponential(scale=4, size=2000)
fig, ax = plt.subplots()
ax.hist(waiting, bins=40)
fig.savefig(OUT / "histogram.png")

# Step 5: names for everything
fig, ax = plt.subplots()
ax.scatter(hours, points, label="one student")
ax.plot([0, 10], [40, 90], color="C1", label="5 points more per hour")
ax.set_title("More learning, more points")
ax.set_xlabel("Learning (hours)")
ax.set_ylabel("Test (points)")
ax.legend()
fig.savefig(OUT / "labels.png")
