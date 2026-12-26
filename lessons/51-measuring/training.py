"""Is the model slow, or the data? Run: uv run training.py

sleep plays the disk and the model, so that you can try it without a GPU.
"""

from time import perf_counter, sleep


def load_batch():
    sleep(0.08)  # read and decode files


def train_step():
    sleep(0.02)  # the model calculates


seconds = {"data": 0.0, "model": 0.0}
for _ in range(20):
    start = perf_counter()
    load_batch()
    middle = perf_counter()
    train_step()
    end = perf_counter()
    seconds["data"] += middle - start
    seconds["model"] += end - middle

total = sum(seconds.values())
for name, value in seconds.items():
    print(f"{name:<6} {value:.1f} s  {value / total:.0%}")
