# Lesson 55: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Change 5, 10, 21.1 and 42.2 kilometers to miles. One kilometer is 0.6214 miles. | One array, one formula, and `np.round(..., 1)`. | `[ 3.1  6.2 13.1 26.2]` |
| 2. Make a chessboard with 8 x 8 fields, 0 and 1. | `(row + column) % 2`, with `np.arange(8)`. | Shape `(8, 8)`, and the sum `32` |
| 3. A picture has whole numbers from 0 to 255. Change them to `float32` numbers from 0 to 1. | `picture.astype(np.float32)` | `0`, `0.2`, `0.4` and `1`, and the type `float32` |

## Harder, optional

4. Run the speed test on your computer with 100 numbers instead of one million. Is the array still faster?
5. What is the largest number in `int32`? Ask `np.iinfo(np.int32)`.
