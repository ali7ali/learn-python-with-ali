## 1. The question

Why is it good to have things in order? Because then you find one of a million numbers in 20 steps.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Half | Binary search looks in the middle |
| 2. Count | One million numbers, 20 steps: O(log n) |
| 3. Merge | Two sorted lists become one: O(n) |
| 4. Sort | Cut, sort both halves, merge |
| 5. Growth | O(n log n) beats O(n²) |
| 6. Real code | `sorted`, `key` and `bisect` |

## 3. Binary search

```python
def binary_search(numbers, wanted):
    low = 0
    high = len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == wanted:
            return middle
        if numbers[middle] < wanted:
            low = middle + 1  # right half
        else:
            high = middle - 1  # left half
    return None
```

The list must be sorted. If it's not, you get a wrong answer, and no error.

## 4. Merge sort

```python
def merge_sort(numbers):
    if len(numbers) <= 1:
        return numbers
    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])
    return merge(left, right)
```

You find `merge` in `lesson.py`.

## 5. Who compares less?

| Numbers | Simple sort, O(n²) | Merge sort, O(n log n) |
| --- | --- | --- |
| 1,000 | 499,500 | 8,697 |
| 2,000 | 1,999,000 | 19,402 |
| 4,000 | 7,998,000 | 42,828 |

## 6. In real code

| You want | Write |
| --- | --- |
| A new sorted list | `sorted(words)` |
| Sort by length | `sorted(words, key=len)` |
| The largest first | `sorted(words, reverse=True)` |
| Sort the list itself | `words.sort()`, it returns `None` |
| The place of a value in a sorted list | `bisect_left(numbers, x)` |

Sorting in Python is stable: if two values have the same key, their order doesn't change.

## 7. In AI: top k

A language model gives every token a probability. `next_token.py` sorts them, keeps the best three, and draws one of them. A binary search in the sorted borders finds the right one.

## 8. Common mistakes

| Mistake | Fix |
| --- | --- |
| Binary search in a list without order | Sort first |
| `low = middle` | `low = middle + 1` |
| `numbers = numbers.sort()` | `numbers = sorted(numbers)` |
| Sorting for one single search | `x in numbers` |

## 9. Your turn

1. Sort models by their score.
2. Count the numbers that are smaller than x.
3. Find the first bad version.

## 10. Check yourself

1. How many steps does binary search need for 2 million numbers?
2. What does `bisect_left([3, 8, 12], 9)` return?
3. When is it worth it to sort before you search?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. At most 21, only one more than for 1 million. 2. 2, the place where 9 belongs. 3. When you search many times.

## Read more

- [Sorting techniques](https://docs.python.org/3/howto/sorting.html)
- [bisect](https://docs.python.org/3/library/bisect.html)
