## 1. The question

How do you start the same program with other settings, without changing the code? With options on the command line, and a file with settings.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. argparse | Values from outside | `parser.add_argument("name")` |
| 2. Help | A help page, for free | `uv run hello.py --help` |
| 3. Options | With or without value | `--lr 0.5`, `--verbose` |
| 4. Logging | Better than print | `log.info("epoch 1")` |
| 5. Config file | Many settings | `small.toml` |
| 6. Who wins? | Which value counts? | defaults, file, command |

## 3. The pattern

```python
import argparse
import logging
from pathlib import Path

log = logging.getLogger("train")


def main():
    parser = argparse.ArgumentParser(description="Train a very small model.")
    parser.add_argument("data", type=Path, help="the file with the text")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--verbose", action="store_true")
    options = parser.parse_args()
    level = logging.DEBUG if options.verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s %(message)s")
    log.info("%d epochs with %s", options.epochs, options.data)


if __name__ == "__main__":
    main()
```

## 4. Kinds of options

| Code | On the command line |
| --- | --- |
| `add_argument("data")` | Required: `story.txt` |
| `add_argument("--epochs", type=int, default=3)` | With a value: `--epochs 10` |
| `add_argument("--verbose", action="store_true")` | A switch: `--verbose` |
| `add_argument("--mode", choices=["train", "test"])` | Only these values |
| `add_argument("files", nargs="+")` | One or more: `a.txt b.txt` |

An option like `--batch-size` becomes `options.batch_size` in the code.

## 5. The levels of a log

| Level | What for |
| --- | --- |
| `debug` | Tiny details, hidden most of the time |
| `info` | Normal news: a new epoch, a saved file |
| `warning` | Look at this, but we can go on |
| `error` | Something failed |

For a log file with the time in each line:

```python
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="train.log",
    encoding="utf-8",
)
```

Print is still right for the result of a program. The log is for the news about the work.

## 6. In AI: one command for each experiment

`train.py` only pretends to train: the loss gets smaller by a simple rule. But the parser, the config file and the log are as in real projects. Save the config file of every experiment with Git. Then you can repeat it.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| No type: `"3" + 1` | `type=int` |
| `type=bool`: even `False` becomes true | `action="store_true"` |
| The command is read during an import | `if __name__ == "__main__":` |
| A secret key in the command | `os.environ["API_KEY"]` |

## 8. Your turn

1. Build a tool that counts the words of a file.
2. Add a switch for small letters.
3. Log a clear error, if the file does not exist.

## 9. Check yourself

1. How do you see all options of an unknown tool?
2. Why does `--lr` have no default in `train.py`?
3. You want to see the `debug` lines. What do you change?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. With `--help`. 2. `None` tells us that nobody wrote it. So the value from the file is used. 3. The level in `basicConfig`: `logging.DEBUG`. In our program: `--verbose`.

## Read more

- [argparse tutorial](https://docs.python.org/3/howto/argparse.html)
- [logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [tomllib](https://docs.python.org/3/library/tomllib.html) and [TOML](https://toml.io)
