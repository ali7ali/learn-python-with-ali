# Lesson 46: tasks

The answers are in `answers.py`.

## Task 1

How do these four programs grow? Say O(1), O(log n), O(n) or O(n²), where n is the length of `numbers`.

```python
# a
for number in numbers:
    print(number)

# b
for x in numbers:
    for y in numbers:
        print(x + y)

# c: the list has at least 10 numbers
for i in range(10):
    print(numbers[i])

# d
n = len(numbers)
while n > 1:
    n = n // 2
```

## Tasks 2 and 3

| Task | Hint | You should see |
| --- | --- | --- |
| 2. `has_pair(numbers, target)`: are there two numbers with this sum? Use one loop. | If you have 2 and need 9, then you look for 7. Keep the numbers that you have seen in a set. | `True False` for the targets 9 and 10 |
| 3. `common_words(first, second)`: the words that are in both lists. | Make a set from the first list. | `['cat']` |

## Harder, optional

4. Run `costs.py`. Add `a.pop()` and `a.pop(0)`. Which one is O(n)?
5. How does `sorted(numbers)` grow? Measure it with 100,000, 200,000 and 400,000 numbers. You find the answer in lesson 47.
