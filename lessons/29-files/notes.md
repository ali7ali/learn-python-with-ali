## 1. The question

A text file is larger than your memory. How can you still read it? Line by line.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Write | Save a text | `open("notes.txt", "w", encoding="utf-8")` |
| 2. Read | Get it back | `file.read()` |
| 3. Line by line | One line at a time | `for line in file:` |
| 4. Paths | The address of a file | `HERE / "data" / "log.txt"` |
| 5. Folders | Search for files | `folder.glob("*.txt")` |
| 6. Big files | Little memory | 185 MB, or less than 1 MB |

## 3. Three letters

| Letter | Meaning | If the file is already there |
| --- | --- | --- |
| none, or `"r"` | read | You read it |
| `"w"` | write | The old text is deleted! |
| `"a"` | append | The new text comes to the end |
| `"x"` | make a new file | You get an error, and nothing is lost |

## 4. A good start for every program with files

```python
from pathlib import Path

HERE = Path(__file__).parent  # the folder of this program
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

with (OUT / "notes.txt").open("w", encoding="utf-8") as file:
    file.write("first line\n")
```

## 5. What a path can do

| Code | Result |
| --- | --- |
| `path.name` | `log.txt` |
| `path.stem` | `log` |
| `path.suffix` | `.txt` |
| `path.parent` | The folder |
| `path.exists()` | `True` or `False` |
| `path.read_text(encoding="utf-8")` | The whole text |
| `path.write_text(text, encoding="utf-8")` | Saves a text, and replaces the old one |
| `folder.glob("*.txt")` | All text files in this folder |
| `folder.rglob("*.txt")` | Also in the folders inside |

## 6. In AI: training text and test text

`split.py` puts 80 percent of the lines into `train.txt`, and the rest into `test.txt`. The model learns only from the first file. With the second one, you check if it can also handle new text. In lesson 39, you learn an even better way to split.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `"w"` for an old file | `"a"`, or another name |
| No `encoding` | `encoding="utf-8"`, always |
| A path that only you have | Start from `Path(__file__).parent` |
| `file.read()` for a huge file | `for line in file:` |

## 8. Your turn

1. Count the lines, words and characters of a file.
2. Find the best loss in a log file.
3. Find the largest files in a folder.

## 9. Check yourself

1. What happens with the old text, if you open a file with `"w"`?
2. Why do you see empty lines, if you print the lines without `strip()`?
3. Why does the loop over a file need so little memory?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. It is gone. 2. The line has a `\n` at the end, and `print` adds one more. 3. Only one line is in the memory, not the whole file.

## Read more

- [Python tutorial: reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [pathlib](https://docs.python.org/3/library/pathlib.html)
