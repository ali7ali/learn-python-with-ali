# Lesson 62: tasks

The answers are in `answers.py`. The pictures are saved in the folder `out`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Draw the temperatures of two cities for one week, in one chart. Give it names and a legend. | Call `ax.plot` twice, each time with a `label`. | Two lines with different colors |
| 2. Throw two dice 10,000 times. Draw a histogram of the sums. | `ax.hist(dice, bins=np.arange(1.5, 13))` gives one bar for each sum. | The highest bar is at 7 |
| 3. Draw `sizes**2` for 1, 10, 100 and 1000, with a log scale. | `ax.loglog(sizes, sizes**2)` | A straight line |

## Harder, optional

4. Find a chart in the news. Does it start at zero? Draw it again in an honest way.
5. Four charts in one picture: `fig, axes = plt.subplots(2, 2)`. Draw one of our four charts in each.
