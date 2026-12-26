"""Count the comparisons of two sorting algorithms. Run: uv run growth.py"""

import random


def simple_sort(numbers):
    """Find the smallest one, again and again."""
    numbers = list(numbers)
    count = 0
    for i in range(len(numbers)):
        smallest = i
        for j in range(i + 1, len(numbers)):
            count += 1
            if numbers[j] < numbers[smallest]:
                smallest = j
        numbers[i], numbers[smallest] = numbers[smallest], numbers[i]
    return numbers, count


def merge_sort(numbers):
    if len(numbers) <= 1:
        return list(numbers), 0
    middle = len(numbers) // 2
    left, a = merge_sort(numbers[:middle])
    right, b = merge_sort(numbers[middle:])
    result = []
    i = j = count = 0
    while i < len(left) and j < len(right):
        count += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:], a + b + count


dice = random.Random(1)
for n in [1000, 2000, 4000]:
    numbers = [dice.random() for _ in range(n)]
    result, simple = simple_sort(numbers)
    other, merged = merge_sort(numbers)
    assert result == other == sorted(numbers)
    print(f"{n}: simple {simple:,}   merge {merged:,}")
