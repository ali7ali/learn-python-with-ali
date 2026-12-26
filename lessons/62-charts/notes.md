## 1. The question

Two charts show the same numbers. One says "a miracle", the other says "almost equal". How do you draw a chart that people understand, and that doesn't lie?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Line | Something changes over time |
| 2. Points | Do two things belong together? |
| 3. Bars | Compare a few groups |
| 4. Histogram | How are the numbers spread? |
| 5. Names | Title, axes with units, legend |
| 6. Honest | Bars start at zero |

## 3. Which chart?

| Question | Chart | Code |
| --- | --- | --- |
| How does it change? | Line | `ax.plot(x, y)` |
| Do two things go together? | Points | `ax.scatter(x, y)` |
| Which group is larger? | Bars | `ax.bar(names, numbers)` |
| How are the numbers spread? | Histogram | `ax.hist(numbers, bins=40)` |

## 4. The pattern

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()  # fig: the paper, ax: one chart
ax.scatter(hours, points, label="one student")
ax.set_title("More learning, more points")
ax.set_xlabel("Learning (hours)")
ax.set_ylabel("Test (points)")
ax.legend()
fig.savefig("points.png")
```

In a notebook, you see the chart at once. In a program, call `plt.show()`.

The colors in our lesson come from the file `course.mplstyle`: `plt.style.use("course.mplstyle")`.

## 5. Honest charts

- Bars start at zero. The eye compares the length.
- A line may start somewhere else, but write the numbers on the axis.
- Points that go together don't show that one causes the other.
- Many people can't see red and green well. In Europe, it's about 1 in 12 men. Use labels or markers, too.

## 6. In AI: read a loss curve

| You see | It means |
| --- | --- |
| Both lines go down | The model learns |
| Training goes down, new data goes up | It learns by heart: overfitting |
| Nothing goes down | Something is wrong, for example the learning rate |

Stop where the line of the new data is at its lowest point.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| Bars from 90 to 93 | `ax.set_ylim(0, 100)` |
| No names on the axes | `ax.set_xlabel("Time (s)")` |
| A line between groups | `ax.bar(drinks, cups)` |
| Only red and green | Also a label or a marker |

## 8. Your turn

1. Two cities in one chart.
2. 10,000 throws of two dice.
3. A log scale, from 1 to 1,000,000.

## 9. Check yourself

1. Which chart shows the heights of 5,000 people?
2. What is the difference between `fig` and `ax`?
3. Why does a loss curve need two lines?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. A histogram. 2. `fig` is the whole picture, `ax` is one chart in it. 3. Only the line with new data shows if the model learns by heart.

## Read more

- [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Matplotlib cheat sheets](https://matplotlib.org/cheatsheets/)
