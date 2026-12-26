"""Track the runs of lesson 74, and draw a chart. Run: uv run example.py"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent / "src"))
from runlog import Tracker
from runlog.charts import chart

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)
(OUT / "runs.db").unlink(missing_ok=True)

rng = np.random.default_rng(0)
x = rng.uniform(-1, 1, 50)
y = 3 * x + 1 + rng.normal(0, 0.1, 50)

tracker = Tracker(OUT / "runs.db")
for name, rate in [("slow", 0.01), ("middle", 0.1), ("fast", 0.5)]:
    with tracker.run(name, {"rate": rate, "steps": 40}) as run:
        w = b = 0.0
        for step in range(1, 41):
            error = w * x + b - y
            run.log(step, loss=(error**2).mean())
            w -= rate * 2 * (error * x).mean()
            b -= rate * 2 * error.mean()

(OUT / "loss.png").write_bytes(chart(tracker.store, "loss"))
best, value = tracker.store.best("loss", lowest=True)
print(f"best: {best.name}, loss {value:.4f}")
tracker.close()
