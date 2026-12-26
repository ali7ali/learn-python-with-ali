"""Lesson 47: search and sort, written by hand. Run: uv run lesson.py"""

import random
from bisect import bisect_left


# Step 1: binary search
def binary_search(numbers, wanted):
    low = 0
    high = len(numbers) - 1
    steps = 0
    while low <= high:
        steps += 1
        middle = (low + high) // 2
        if numbers[middle] == wanted:
            return middle, steps
        if numbers[middle] < wanted:
            low = middle + 1  # too small: go to the right half
        else:
            high = middle - 1  # too big: go to the left half
    return None, steps


numbers = [3, 8, 12, 17, 25, 31, 40]
print(binary_search(numbers, 31))
print(binary_search(numbers, 9))

# Step 2: one million numbers
print(binary_search(range(1_000_000), 999_999))


# Step 3: merge two sorted lists
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


print(merge([3, 8, 40], [12, 17, 25]))


# Step 4: merge sort
def merge_sort(numbers):
    if len(numbers) <= 1:
        return numbers
    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])
    return merge(left, right)


print(merge_sort([17, 3, 40, 8, 25, 12]))

dice = random.Random(1)
for _ in range(1000):
    test = [dice.randrange(100) for _ in range(dice.randrange(20))]
    assert merge_sort(test) == sorted(test)
print("1000 tests passed")

# Step 6: in real code
words = ["banana", "fig", "cherry", "kiwi"]
print(sorted(words))
print(sorted(words, key=len))
print(sorted(words, key=len, reverse=True))

position = bisect_left(numbers, 31)
print(position, numbers[position] == 31)
print(bisect_left(numbers, 9))
