"""Fit a line with three learning rates, and track every run. Run: uv run example.py"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent / "src"))
from runlog import Tracker

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)
(OUT / "runs.db").unlink(missing_ok=True)  # start again each time

rng = np.random.default_rng(0)
x = rng.uniform(-1, 1, 50)
y = 3 * x + 1 + rng.normal(0, 0.1, 50)

tracker = Tracker(OUT / "runs.db")
for rate in [0.01, 0.1, 0.5]:
    settings = {"rate": rate, "steps": 40, "seed": 0}
    with tracker.run("line", settings) as run:
        w = b = 0.0
        for step in range(1, settings["steps"] + 1):
            error = w * x + b - y
            run.log(step, loss=(error**2).mean())
            w -= rate * 2 * (error * x).mean()
            b -= rate * 2 * error.mean()

try:
    with tracker.run("broken", {"rate": "fast"}) as run:
        run.log(1, loss=float("fast"))
except ValueError as error:
    print("the last run stopped:", error)
tracker.close()
