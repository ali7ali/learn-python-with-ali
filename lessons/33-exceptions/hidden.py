"""Why you should not catch everything. Run: uv run hidden.py"""


def average(numbers):
    try:
        return sum(numbers) / len(numbrs)  # noqa: F821
    except:  # noqa: E722
        return 0


print(average([1, 2, 6]))
