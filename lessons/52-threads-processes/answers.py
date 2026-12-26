"""Lesson 52: answers to the tasks. Try first."""

from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from threading import Lock
from time import sleep


# Task 1: ask three servers at the same time
def ask(server):
    sleep(0.2)
    return server.upper()


# Task 2: a big sum in four parts
def part_sum(borders):
    start, stop = borders
    return sum(n * n for n in range(start, stop))


# Task 3: a counter that is safe
class Counter:
    def __init__(self):
        self.value = 0
        self.lock = Lock()

    def add(self):
        with self.lock:
            self.value += 1


def main():
    with ThreadPoolExecutor() as pool:
        print(list(pool.map(ask, ["a", "b", "c"])))

    parts = [(0, 250_000), (250_000, 500_000), (500_000, 750_000), (750_000, 1_000_000)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        total = sum(pool.map(part_sum, parts))
    print(total == sum(n * n for n in range(1_000_000)))

    counter = Counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        for _ in range(1000):
            pool.submit(counter.add)
    print(counter.value)


if __name__ == "__main__":
    main()
