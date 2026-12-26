"""Lesson 47: answers to the tasks. Try first."""

from bisect import bisect_left

# Task 1: sort by the score, best first
models = [("small", 0.71), ("large", 0.93), ("medium", 0.85)]
print(sorted(models, key=lambda model: model[1], reverse=True))


# Task 2: how many numbers are smaller than x? The list is sorted.
def count_smaller(numbers, x):
    return bisect_left(numbers, x)


print(count_smaller([3, 8, 12, 17, 25], 13))


# Task 3: the first bad version. Good, good, good, bad, bad ...
def first_bad(is_bad, n):
    low = 1
    high = n
    while low < high:
        middle = (low + high) // 2
        if is_bad(middle):
            high = middle  # maybe this is the first one
        else:
            low = middle + 1
    return low


print(first_bad(lambda version: version >= 700, 1000))
