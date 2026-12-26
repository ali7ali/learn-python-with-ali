# Lesson 51: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Count 6,000 words with your own loop, and with `Counter`. Which one is faster? | `min(repeat(..., number=100, repeat=5)) / 100`. First check that both give the same result. | On our computer, `Counter` was about 1.7 times faster |
| 2. `new_time(total, part, faster)`: how long does the whole program need, if one part becomes faster? | The rest stays the same. | `28.0 82.0` for `(100, 80, 10)` and `(100, 20, 10)` |
| 3. Make a small and a large list. Let `tracemalloc` tell you which line takes more memory. | `tracemalloc.take_snapshot().statistics("lineno")` gives a list. The largest one is first. | The line with the large list, and about 5 MB |

## Harder, optional

4. Profile one of your own programs from this course. Which function is the first one in the list? Did you expect it?
5. Python 3.15 has a second profiler, which only looks at your program many times in a second. Read about `profiling.sampling`. Why does it slow the program down less?
