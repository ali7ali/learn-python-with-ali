# Lesson 50: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `short` returns `a + b`. `long` saves it in `result` first, and then returns `result`. Compare them with `dis.dis`. | Look for `STORE_FAST`. In new versions, Python can put two instructions together. | The bytecode of `long` is not shorter |
| 2. How many bytes do 1,000 numbers need in a list? And in `array("q", numbers)`? | `sys.getsizeof(numbers)` plus the size of every number. The `q` means: whole numbers with 8 bytes. | `36856 8080` |
| 3. Inside a function, write `Box("one")`, and then `box = Box("two")`. When is each box freed? | `__del__` prints a message. Who points to the first box? | `free one`, `end of work two`, `free two` |

## Harder, optional

4. Run `three_sums.py` on your computer. How many times faster is NumPy?
5. Change `orders.py`, so that it uses lists and a comprehension instead of NumPy. Do the big orders still help?
