## 1. The question

The same function is in three programs, and a bug is in all three copies. How do you write it only once? You put it into its own file, and import it.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Module | A Python file that others can import | `import tools` |
| 2. Three imports | With the name, one function, or a short name | `from tools import shorten` |
| 3. Main | Run it, or import it? | `if __name__ == "__main__":` |
| 4. Package | A folder with modules | `from textkit.count import top_words` |
| 5. Library | Tools that Python already has | `random`, `datetime` |
| 6. The trap | A file with the name of a known module | `random.py` |

## 3. One file, two jobs

```python
"""tools.py: a tool for others, and a small program."""


def shorten(text, limit=100):
    if len(text) <= limit:
        return text
    return text[:limit] + "..."


if __name__ == "__main__":
    print(shorten("Attention is all you need", 9))
```

| What you do | `__name__` is | The last line runs |
| --- | --- | --- |
| `uv run tools.py` | `"__main__"` | Yes |
| `import tools` | `"tools"` | No |

## 4. Good modules to know

| Module | What for | Lesson |
| --- | --- | --- |
| `math`, `statistics` | Numbers, averages | 4 |
| `random` | Luck, with a seed | 19 |
| `datetime` | Dates and times | 27 |
| `collections` | `Counter`, `defaultdict` | 17 |
| `pathlib` | Files and folders | 29 |
| `json`, `csv` | Data | 31 |
| `re` | Patterns in a text | 32 |

## 5. In AI: where do I look first?

| File | What it does |
| --- | --- |
| `README.md` | What is it, and how do I start it? |
| `data.py` | Loads and cleans the texts |
| `model.py` | The network itself |
| `train.py` | Imports both, and learns |
| `generate.py` | Uses the finished model |
| `config.toml` | All the settings |

Start with the imports in `train.py`. They are a map of the project. The names are different in every project, but the jobs are the same.

## 6. Good to know

- Python runs a module only one time, even if you import it in many files.
- Python looks in the folder of the program first, then in the standard library, then in the installed packages. `sys.path` shows the list.
- The order at the top of a file: standard library, installed packages, your own modules. Ruff sorts them for you (lesson 35).
- `from .clean import clean` with a dot in front means: from the same package. You will see it in many libraries.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `import tools.py` | `import tools` |
| A file with the name `random.py`, `torch.py` or `test.py` | Another name, for example `dice.py` |
| `from tools import *` | `from tools import shorten` |
| Work starts during the import | `if __name__ == "__main__":` |

## 8. Your turn

1. `same_text`: compare two texts after cleaning.
2. `days_until`: how many days until your exam?
3. `pick`: random examples, but always the same ones.

## 9. Check yourself

1. What is `__name__`, if somebody imports the file `clean.py`?
2. Your file is called `json.py`, and `import json` acts strangely. Why?
3. What is the difference between a module and a package?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `"clean"`. 2. Python finds your own file first. 3. A module is a file, and a package is a folder with modules.

## Read more

- [Python tutorial: modules](https://docs.python.org/3/tutorial/modules.html)
- [The standard library](https://docs.python.org/3/library/index.html)
- [random](https://docs.python.org/3/library/random.html) and [datetime](https://docs.python.org/3/library/datetime.html)
