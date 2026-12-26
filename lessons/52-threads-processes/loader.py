"""Prepare the next batches while the model works. Run: uv run loader.py"""

from concurrent.futures import ThreadPoolExecutor
from time import perf_counter, sleep


def load_batch(i):
    sleep(0.08)  # read files
    return i


def train_step(batch):
    sleep(0.02)  # the model calculates


def train(batches):
    start = perf_counter()
    for batch in batches:
        train_step(batch)
    return perf_counter() - start


def main():
    print(f"without workers: {train(map(load_batch, range(40))):.1f} s")
    with ThreadPoolExecutor(max_workers=4) as pool:
        print(f"with 4 workers:  {train(pool.map(load_batch, range(40))):.1f} s")


if __name__ == "__main__":
    main()
