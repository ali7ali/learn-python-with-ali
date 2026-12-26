"""Four heavy calculations with threads and with processes. Run: uv run calculating.py"""

import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from time import perf_counter


def heavy(n):
    return sum(i * i for i in range(n))


def measure(name, pool=None):
    jobs = [20_000_000] * 4
    start = perf_counter()
    results = list(pool.map(heavy, jobs)) if pool else [heavy(job) for job in jobs]
    assert len(set(results)) == 1
    print(f"{name:<11} {perf_counter() - start:.1f} s")


def main():
    print("GIL:", sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else True)
    measure("one by one")
    with ThreadPoolExecutor(max_workers=4) as pool:
        measure("4 threads", pool)
    with ProcessPoolExecutor(max_workers=4) as pool:
        measure("4 processes", pool)


if __name__ == "__main__":
    main()
