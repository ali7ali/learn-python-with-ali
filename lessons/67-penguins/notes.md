## 1. The question

Three species of penguins live near Palmer Station in Antarctica. Can we tell the species, if we only measure the bill?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Question | Load the data, and look at it |
| 2. Clean | What is missing, and does it matter? |
| 3. Table | The means of each species |
| 4. Chart | All the penguins together |
| 5. Groups | One color for each species |
| 6. Rule | Two borders, and a test |

The whole project is in `penguins.ipynb`. The same code is also in `explore.py`.

## 3. Clean

344 penguins, 2 without a bill. We leave these 2 out, so 342 stay. For 11 penguins, the sex is missing, but we don't need it here. So they stay.

```python
penguins = raw.dropna(subset=["bill_length_mm", "bill_depth_mm"])
```

## 4. The means

| Species | Bill length (mm) | Bill depth (mm) |
| --- | --- | --- |
| Adelie | 38.8 | 18.3 |
| Chinstrap | 48.8 | 18.4 |
| Gentoo | 47.5 | 15.0 |

## 5. The surprise: Simpson's paradox

| Penguins | Correlation of length and depth |
| --- | --- |
| All together | -0.24 |
| Adelie | 0.39 |
| Chinstrap | 0.65 |
| Gentoo | 0.64 |

All together, longer bills look flatter. But inside every species, longer bills are deeper. So always ask: are there groups in my data?

## 6. The rule

```python
def guess(length, depth):
    if length < 43:
        return "Adelie"
    if depth < 17:
        return "Gentoo"
    return "Chinstrap"
```

| Test | Right |
| --- | --- |
| First part, 239 penguins | 92.1 % |
| Test part, 103 penguins | 88.3 % |
| Always "Adelie", on the test part | 41.7 % |

**To be honest:** our charts showed all the penguins, also the test part. In a real project, put the test part away before you draw anything.

**In AI:** this rule is a small model. In machine learning, a program finds the borders. Always begin with a simple rule, and then see if a large model is better.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| `raw.dropna()` throws away good data | `dropna(subset=[...])` |
| Forget the groups | One color for each group |
| Test with data that you already used | Keep a test part |
| A notebook that ran in a wild order | Restart, and run all |

## 8. Your turn

1. How heavy are the penguins, by species and sex?
2. Is a penguin with longer flippers heavier? Also inside the groups?
3. Which species lives on which island?

## 9. Check yourself

1. Why is -0.24 not a good answer to "are longer bills deeper"?
2. Why do we compare the rule with "always Adelie"?
3. Which number do you write in your report: 92.1 % or 88.3 %?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. It mixes three species. 2. It shows how good you are without knowing anything. 3. 88.3 %, from the test part.

## Read more

- [The palmerpenguins data](https://allisonhorst.github.io/palmerpenguins/)
- [Simpson's paradox](https://plato.stanford.edu/entries/paradox-simpson/)
