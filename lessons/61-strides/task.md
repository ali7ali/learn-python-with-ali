# Lesson 61: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Guess the strides of `np.zeros((2, 3, 4), dtype=np.float32)`. | Begin with the last one: `float32` has 4 bytes. | `(48, 16, 4)` |
| 2. `np.arange(12, dtype=np.int64).reshape(3, 4)`: at which byte is the number in row 2, column 1? | `row * strides[0] + column * strides[1]` | Byte `72`, the number `9` |
| 3. Look at the strides of `np.broadcast_to(line, (1_000_000, 3))`. | How can a million rows need no memory? | `(0, 8)`: a step of 0 bytes |

## Harder, optional

4. Run `walk.py` on your computer. How large is the difference?
5. Save a text as tokens with `uint16`, open it with `np.memmap`, and make batches from it. This is how small language models are trained.
