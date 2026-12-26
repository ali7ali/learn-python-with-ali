"""Eight downloads, one after the other and with threads. Run: uv run waiting.py

sleep plays the internet, so that the result is the same for everybody.
"""

from concurrent.futures import ThreadPoolExecutor
from time import perf_counter, sleep


def download(name):
    sleep(0.5)  # wait for the answer
    return f"{name} is here"


def main():
    names = [f"file{i}" for i in range(8)]

    start = perf_counter()
    one_by_one = [download(name) for name in names]
    print(f"one by one: {perf_counter() - start:.1f} s")

    start = perf_counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        together = list(pool.map(download, names))
    print(f"8 threads:  {perf_counter() - start:.1f} s")

    print(together == one_by_one, together[0])


if __name__ == "__main__":
    main()
