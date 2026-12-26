"""Two ways to look for a duplicate. Run: uv run duplicates.py"""

from time import perf_counter


def slow(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                return True
    return False


def fast(numbers):
    seen = set()
    for number in numbers:
        if number in seen:
            return True
        seen.add(number)
    return False


if __name__ == "__main__":
    for n in [10_000, 20_000]:
        numbers = list(range(n))
        for function in [slow, fast]:
            start = perf_counter()
            result = function(numbers)
            seconds = perf_counter() - start
            print(f"{n} {function.__name__}: {result}, {seconds:.4f} seconds")
