"""Lesson 51: answers to the tasks. Try first."""

import tracemalloc
from collections import Counter
from timeit import repeat


# Task 1: which one is faster?
def count_by_hand(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


words = "the cat sat on the mat".split() * 1000
assert count_by_hand(words) == Counter(words)
for function in [count_by_hand, Counter]:
    best = min(repeat(lambda f=function: f(words), number=100, repeat=5)) / 100
    print(f"{function.__name__}: {best * 1000:.2f} ms")


# Task 2: how much faster can the whole program be?
def new_time(total, part, faster):
    """part seconds of the total become faster times faster."""
    return total - part + part / faster


print(new_time(100, 80, 10), new_time(100, 20, 10))

# Task 3: which line takes the memory?
tracemalloc.start()
small = list(range(1000))
large = [str(n) for n in range(100_000)]
top = tracemalloc.take_snapshot().statistics("lineno")[0]
print("line", top.traceback[0].lineno, "takes", round(top.size / 1_000_000), "MB")
