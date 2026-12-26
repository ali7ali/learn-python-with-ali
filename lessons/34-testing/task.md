# Lesson 34: tasks

Make a file `test_clean.py`, and put this function into it. Then write the tests under it.

```python
def clean(text):
    """Return a text in small letters, with single spaces."""
    return " ".join(text.lower().split())
```

Run them with `uv run pytest test_clean.py`. The answers are in `answers.py`: `uv run pytest answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `test_clean`: a normal text. | You must know the right result yourself. | `1 passed` |
| 2. `test_clean_edge_cases`: four cases with one function. | `@pytest.mark.parametrize`. An empty text? Only spaces? One letter? A new line? | `5 passed` |
| 3. `test_clean_needs_a_string`: what happens with `clean(42)`? | Try it first. Then `with pytest.raises(...)`. | `6 passed` |

## Harder, optional

4. Break the function on purpose: take out `lower()`. How many tests fail? If no test fails, a test is missing.
5. Test the softmax in `example`: the result must not change, if you add 5 to every score. Which rule is this?
