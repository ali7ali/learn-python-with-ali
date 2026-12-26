## 1. The question

The program runs, and there is no error. But is the result right? And is it still right tomorrow, after your next change? Tests answer this in one second.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. assert | This must be true | `assert 1 + 1 == 2` |
| 2. First test | A function with `test_` in front | `def test_half_correct():` |
| 3. A failed test | Read the message, repair the bug | `OverflowError` |
| 4. Edge cases | Empty, only one, huge, all the same | `@pytest.mark.parametrize` |
| 5. Errors | I expect an error here | `with pytest.raises(ValueError):` |
| 6. Floats | Almost equal | `pytest.approx(1.0)` |

## 3. The pattern

```python
import pytest
from metrics import accuracy


def test_half_correct():
    assert accuracy([1, 0, 1, 1], [1, 1, 1, 0]) == 0.5


@pytest.mark.parametrize(
    ("predictions", "targets", "expected"),
    [([1], [1], 1.0), ([1], [0], 0.0), ([], [], 0.0)],
)
def test_edge_cases(predictions, targets, expected):
    assert accuracy(predictions, targets) == expected


def test_different_lengths():
    with pytest.raises(ValueError, match="same length"):
        accuracy([1, 0], [1])
```

## 4. Useful commands

| Command | What it does |
| --- | --- |
| `uv run pytest` | Runs all the tests |
| `uv run pytest test_metrics.py` | Only this file |
| `uv run pytest -k softmax` | Only tests with this word in the name |
| `uv run pytest -x` | Stops at the first failed test |
| `uv run pytest --lf` | Only the tests that failed the last time |

## 5. The bug in softmax

`math.exp(1000)` is a number with more than 400 digits. A float ends at about 1.8 · 10³⁰⁸. The repair: subtract the largest score from all the scores. The largest power is then `exp(0)`, which is 1. The result is the same, because this change divides every power by the same number.

## 6. In AI: test the shapes

- Check the shape after each important step: `assert shape(result) == (2, 2)`.
- Run everything one time with a tiny model and tiny data, before the long run.
- Can the model learn ten examples by heart? If not, there is a bug.

## 7. Good to know

- `== 0.5` in our tests is fine, because 0.5 is exact as a float, and 2 / 4 too. If you are not sure, use `approx`.
- Use `assert` for tests, and for things that can never happen. For wrong values from outside, use `raise`. Python can switch off all asserts with the option `-O`.
- One test should check one thing. Then its name tells you what is broken.

## 8. Common mistakes

| Mistake | Fix |
| --- | --- |
| The name does not start with `test` | `def test_accuracy():` |
| `assert total == 1.0` for floats | `assert total == pytest.approx(1.0)` |
| The result of the function is copied into the test | Use a result that you know |
| Only the easy case | Go to the edges |

## 9. Your turn

1. Test a function that cleans a text.
2. Test four edge cases with one function.
3. Test what happens with a number.

## 10. Check yourself

1. How does pytest find your tests?
2. Which four questions help you to find edge cases?
3. When does a test with `pytest.raises` fail?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. By the names: files and functions start with `test_`. 2. Empty? Only one? Huge? All the same? 3. If the error does not come, or if it is a different one.

## Read more

- [pytest: get started](https://docs.pytest.org/en/stable/getting-started.html)
- [pytest: parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html)
