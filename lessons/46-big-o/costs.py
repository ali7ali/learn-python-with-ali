"""What do lists and dictionaries cost? Run: uv run costs.py"""

from timeit import timeit


def cost(code, setup, number):
    """The time of one run, in microseconds (millionths of a second)."""
    return timeit(code, setup, number=number) / number * 1_000_000


for n in [10_000, 100_000, 1_000_000]:
    setup = f"n = {n}; a = list(range(n)); d = dict.fromkeys(a)"
    print(
        f"{n:>9,}",
        f"a[n // 2]: {cost('a[n // 2]', setup, 100_000):.2f}",
        f"a.append(0): {cost('a.append(0)', setup, 100_000):.2f}",
        f"-1 in d: {cost('-1 in d', setup, 100_000):.2f}",
        f"a.insert(0, 0): {cost('a.insert(0, 0)', setup, 100):.1f}",
        f"-1 in a: {cost('-1 in a', setup, 20):.1f}",
        sep="   ",
    )
