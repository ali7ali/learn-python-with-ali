## 1. The question

Your program is slow. Which line is it? Don't guess. Measure!

## 2. The six steps

| Step | What we learn | Tool |
| --- | --- | --- |
| 1. Stopwatch | More than one try, take the best | `perf_counter` |
| 2. timeit | For very short code | `timeit.repeat` |
| 3. Profiler | Where does the time go? | `cProfile` |
| 4. Repair | Only the slow part, then measure again | Big O |
| 5. Memory | The peak is the important number | `tracemalloc` |
| 6. Less memory | One value at a time | a generator |

## 3. Measure short code

```python
from timeit import repeat

words = ["token"] * 1000
best = min(repeat(lambda: " ".join(words), number=1000, repeat=5)) / 1000
print(f"{best * 1_000_000:.1f} microseconds")
```

## 4. Find the slow function

```
uv run python -m cProfile -s tottime prepare.py
```

| Column | Meaning |
| --- | --- |
| `ncalls` | How often was it called? |
| `tottime` | The time in this function itself |
| `cumtime` | The time with all the functions that it calls |

In `prepare.py`, one method needs 0.44 of 0.46 seconds: `list.index`. A dictionary makes the work 100 times faster, with the same result.

## 5. Measure the memory

```python
import tracemalloc

tracemalloc.start()
total = sum([n * n for n in range(1_000_000)])
print(tracemalloc.get_traced_memory()[1] / 1_000_000, "MB")  # about 40
tracemalloc.stop()
```

Without the square brackets, it's a generator. Then the peak is less than 0.001 MB.

## 6. How much can you win?

A program needs 100 seconds.

| The part | becomes 10 times faster | New time |
| --- | --- | --- |
| 80 seconds | 8 seconds | 28 seconds |
| 20 seconds | 2 seconds | 82 seconds |

So always begin with the largest part. This is known as Amdahl's law.

## 7. In AI: the model, or the data?

`training.py` measures both parts of a training. In our example, the data needs 80 percent. Then a faster graphics card doesn't help much. Lesson 52 shows how to load the next batch while the model works.

## 8. Common mistakes

| Mistake | Better |
| --- | --- |
| Guessing | Use the profiler |
| Only one try | The best of five |
| Work on a small part | Begin with the largest one |
| Fast, but wrong | Tests first, speed second |

## 9. Your turn

1. Compare your own loop with `Counter`.
2. Write `new_time`.
3. Find the line that takes the most memory.

## 10. Check yourself

1. Why do we take the best time, and not the average?
2. A function has a small `tottime` and a large `cumtime`. What does it mean?
3. `sys.getsizeof` says that a list needs 800,056 bytes. Is that everything?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Other programs can only make it slower. The best try was disturbed the least. 2. It's fast itself, but it calls something slow. 3. No. The objects in the list are not counted.

## Read more

- [timeit](https://docs.python.org/3/library/timeit.html)
- [The Python profilers](https://docs.python.org/3/library/profile.html)
- [tracemalloc](https://docs.python.org/3/library/tracemalloc.html)
