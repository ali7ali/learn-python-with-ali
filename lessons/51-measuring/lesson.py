"""Lesson 51: measure the time and the memory. Run: uv run lesson.py"""

import sys
import tracemalloc
from time import perf_counter
from timeit import repeat


# Step 1: a stopwatch, and more than one try
def work():
    return sum(n * n for n in range(200_000))


times = []
for _ in range(5):
    start = perf_counter()
    work()
    times.append(perf_counter() - start)
print([f"{seconds * 1000:.1f}" for seconds in times], "ms")
print(f"best: {min(times) * 1000:.1f} ms")

# Step 2: timeit for very short code
words = ["token"] * 1000


def with_plus():
    text = ""
    for word in words:
        text = text + " " + word
    return text


def with_join():
    return " ".join(words)


for function in [with_plus, with_join]:
    best = min(repeat(function, number=1000, repeat=5)) / 1000
    print(f"{function.__name__}: {best * 1_000_000:.1f} microseconds")

# Step 5: memory
numbers = list(range(1000, 101_000))
print(sys.getsizeof(numbers))  # only the list, not the numbers in it


def peak(function):
    tracemalloc.start()
    function()
    result = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return result


print(f"list:      {peak(lambda: sum([n * n for n in range(1_000_000)])) / 1_000_000:.1f} MB")
print(f"generator: {peak(lambda: sum(n * n for n in range(1_000_000))) / 1_000_000:.4f} MB")
