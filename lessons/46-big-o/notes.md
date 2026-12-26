## 1. The question

What happens to your program when the data gets twice as large? Big O answers this before you run the code.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Count | Count steps, not seconds, and think of the worst case |
| 2. A line | O(n): twice the data, twice the work |
| 3. A square | O(n²): twice the data, four times the work |
| 4. Halving | O(log n): a thousand times more data, ten steps more |
| 5. Constant | O(1): always the same cost |
| 6. Compare | 28 hours, or a tenth of a second |

## 3. How to read your own code

| You see | Growth |
| --- | --- |
| No loop, an index, a dictionary | O(1) |
| The problem is cut in half each time | O(log n) |
| One loop over the data | O(n) |
| Two loops, one after the other | O(n): the 2 doesn't matter |
| A loop inside a loop, both over the data | O(n²) |

## 4. What lists and dictionaries cost

| Code | Growth | 10,000 items | 1,000,000 items |
| --- | --- | --- | --- |
| `numbers[i]` | O(1) | 0.03 µs | 0.03 µs |
| `numbers.append(x)` | O(1) on average | 0.02 µs | 0.02 µs |
| `x in dictionary` | O(1) on average | 0.02 µs | 0.02 µs |
| `numbers.insert(0, x)` | O(n) | 1.9 µs | 324 µs |
| `x in numbers` | O(n) | 85 µs | 11,707 µs |

The times are from our computer. Run `costs.py` to see yours. 1 µs is one millionth of a second.

## 5. The same question, a better idea

```python
def has_duplicate(numbers):
    seen = set()
    for number in numbers:
        if number in seen:  # O(1)
            return True
        seen.add(number)
    return False
```

One loop and a set: O(n). Comparing all pairs is O(n²).

## 6. In AI: attention

In attention, every token looks at every other token. 1,000 tokens make 1,000,000 pairs, and 2,000 tokens make 4,000,000. That's why long texts are expensive.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| `if word in long_list` inside a loop | Use a set |
| `numbers.insert(0, x)` for every value | `append`, or a deque (lesson 49) |
| One line is one step | `sum(numbers)` does n steps |
| Making code for 50 items fast | Simple code first |

## 8. Your turn

1. Name the growth of four small programs.
2. Find two numbers with the right sum, with one loop.
3. Find the words that are in both texts.

## 9. Check yourself

1. A function needs 3n + 10 steps. What is its Big O?
2. An O(n²) program needs 1 second for 1,000 items. How long for 10,000?
3. How many steps does halving need for one billion?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. O(n). 2. About 100 seconds, because 10 times the data is 100 times the work. 3. About 30.

## Read more

- [Time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html)
- [timeit](https://docs.python.org/3/library/timeit.html)
