## 1. The question

How do you save a dictionary, a million training examples, or a table? With three simple formats that almost every program can read.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. JSON | From Python to a string, and back | `json.dumps`, `json.loads` |
| 2. JSON file | Save and load settings | `config.json` |
| 3. JSON Lines | One record in each line | `reviews.jsonl` |
| 4. CSV | Read a table | `csv.DictReader` |
| 5. Write CSV | Save a table | `csv.DictWriter` |
| 6. Which one? | One job for each format | see below |

## 3. Which format for which job?

| Format | Good for | Not so good for |
| --- | --- | --- |
| JSON | Settings, answers from servers | Millions of records: you must load all of it |
| JSON Lines | Training data, logs | Reading by eye, if the lines are long |
| CSV | Simple tables for people | Lists inside of a cell, and types |
| Parquet | Very large tables | Reading by eye: it is not a text file |

## 4. Python and JSON

| Python | JSON |
| --- | --- |
| `dict` | object `{ }` |
| `list`, `tuple` | array `[ ]` |
| `str` | string, always with double quotes |
| `int`, `float` | number |
| `True`, `False` | `true`, `false` |
| `None` | `null` |
| `set` | not possible: make a list first |

Keys are always strings in JSON. So `{1: "a"}` comes back as `{"1": "a"}`.

## 5. The patterns

```python
# JSON Lines: read
with path.open(encoding="utf-8") as file:
    records = [json.loads(line) for line in file]

# JSON Lines: write
with path.open("w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

# CSV: read, and make real numbers
with path.open(encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        loss = float(row["loss"])
```

## 6. In AI: check the training data

`check_data.py` reads the training data of a chatbot. Each line is a conversation: a list of messages with a `role` and a `content`. The program finds the bad lines, and tells you their numbers. Always do this before a training. A model never says that its data is bad.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| Single quotes in a JSON file | Double quotes |
| Calculating with strings from CSV | `float(row["loss"])` |
| `line.split(",")` for a CSV file | `csv.DictReader(file)` |
| `json.loads(file.read())` for JSON Lines | `json.loads(line)` for each line |

## 8. Your turn

1. Change one value in a JSON text.
2. Turn a CSV table into JSON Lines, with real numbers.
3. Count the labels in JSON Lines.

## 9. Check yourself

1. What does the `s` in `dumps` mean?
2. Which type has every value that comes from a CSV file?
3. Why is JSON Lines better than JSON for a million examples?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. String. 2. `str`. 3. You can read and write one record at a time.

## Read more

- [json](https://docs.python.org/3/library/json.html) and [csv](https://docs.python.org/3/library/csv.html)
- [JSON Lines](https://jsonlines.org)
- [Why pickle is not safe](https://docs.python.org/3/library/pickle.html)
