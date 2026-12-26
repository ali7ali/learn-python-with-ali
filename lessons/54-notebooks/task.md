# Lesson 54: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Make a notebook with a title, a list with your steps of three days, the largest number, and the mean. | One text cell, then one cell for each idea. | For `[4000, 8500, 6100]`: `8500 6200.0` |
| 2. Repair `broken.ipynb`. | Restart, and run all. Which cell is in the wrong place? | No `NameError`, and the result `12` |
| 3. Write a function that takes only the code out of a notebook file. | `json.loads`, then keep cells with `cell["cell_type"] == "code"`. | The two code cells of `first.ipynb` |

## Harder, optional

4. Open `first.ipynb` in Colab. Then measure `sum(range(1000))` there with `%timeit`. Is that computer faster than yours?
5. Change `check_order.py`, so that it checks all the notebooks in a folder.
