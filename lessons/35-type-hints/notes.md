## 1. The question

What does a function want, and what does it give back? With type hints, the first line tells you. And a tool can use them to find mistakes, before the program runs.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Read them | What do they say? | `list[float]` |
| 2. Write them | For your functions | `def average(numbers: list[float]) -> float:` |
| 3. Maybe None | A value, or nothing | int or None |
| 4. Check | Find the mistakes | `uv run mypy wrong.py` |
| 5. Ruff | Find bad style | `uv run ruff check --fix` |
| 6. Format | Always the same look | `uv run ruff format` |

## 3. How to read them

```python
text: str  # a string
numbers: list[float]  # a list of floats
vocab: dict[str, int]  # words, and their numbers
shape: tuple[int, int]  # exactly two whole numbers
sizes: tuple[int, ...]  # any number of whole numbers
word_id: int | None  # a whole number, or nothing
function: Callable[[float], float]  # a function: float in, float out
texts: Iterable[str]  # everything that you can loop over


def save(path: str) -> None: ...  # gives nothing back
```

`Callable` and `Iterable` come from `collections.abc`. In older code, you see `Optional[int]`, `List[int]` and `Dict[str, int]` from the module `typing`. They mean the same as `int | None`, `list[int]` and `dict[str, int]`.

## 4. Python does not check them

```python
def double(x: int) -> int:
    return x * 2


print(double("ab"))  # abab
```

Type hints are for people, for your editor, and for tools. Not for the running program.

## 5. The tools

| Tool | What it does |
| --- | --- |
| mypy | Checks the types. We use it in this course |
| Pyright | Checks the types too. It is made by Microsoft |
| ty, Pyrefly | Newer and very fast type checkers |
| Ruff | Finds typical mistakes and bad style, and formats the code |

The rules for Ruff are in `pyproject.toml`:

```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "N", "UP", "B"]
```

## 6. In AI: read a real line

In PyTorch, softmax starts like this (shortened): it takes an `input` of the type `Tensor`, and a `dim` that is a whole number or `None`. After the arrow, there is `Tensor`. The type hint does not tell you the shape of the tensor. Many people write it into a comment: `# (batch, time, channels)`.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| "Python checks my type hints" | Run a tool |
| `def f(x: 5):` | `def f(x: int = 5):` |
| The function can return `None`, but it does not say so | Add `None` to the type |
| `list(float)` | `list[float]` |

## 8. Your turn

1. Add the types to `shorten`.
2. `best_word`: the word with the highest chance, or `None`.
3. `shout`: use a value that could be `None`.

## 9. Check yourself

1. What does `dict[str, list[int]]` mean?
2. What happens, if you call `double("ab")`, and `double` wants an `int`?
3. Does `ruff format` change what your program does?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. A dictionary: the keys are strings, and the values are lists of whole numbers. 2. Python runs it anyway. A type checker shows an error. 3. No, only how the code looks.

## Read more

- [Python: typing](https://docs.python.org/3/library/typing.html)
- [mypy: cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
- [Ruff](https://docs.astral.sh/ruff/)
