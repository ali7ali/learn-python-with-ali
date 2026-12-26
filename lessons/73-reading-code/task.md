# Lesson 73: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Read `data.py`. How does "rome" become numbers, and back? Why are there 27 numbers, and not 26? | `encode` and `decode`. Look for `END`. | `[18, 15, 13, 5]` |
| 2. How many numbers does the model have, with 1, 2 and 4 layers? Guess the third one before you run it. | `sum(p.numel() for p in model.parameters())` | `15035`, `27739`, `53147`: each layer adds 12704 |
| 3. Give the model 17 letters. What breaks, and in which line? | `torch.zeros(1, 17, dtype=torch.long)` | `IndexError: index out of range in self`. The table `places` has only 16 rows |

## Harder, optional

4. Open [nanoGPT](https://github.com/karpathy/nanoGPT), and find the entry point, the config, and B, T, C.
5. Replace `cities.txt` with your own list of names, one in each line, only with the letters a to z. What does the model invent?
