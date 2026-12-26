# Lesson 31: tasks

The table is in `data/scores.csv`. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `with_layers(text, layers)` returns the JSON text with another number of layers. | `loads`, change the dictionary, `dumps`. | `{"name": "tiny", "layers": 4}` |
| 2. `csv_to_jsonl(path)` returns one line of JSON for each row. | `csv.DictReader`, then `float` for the loss, and `int` for the epochs. | `{"model": "small", "loss": 0.42, "epochs": 10}` |
| 3. `count_labels(lines)` counts how often every label appears. | A dictionary and `get`, or `Counter`. | `{'good': 2, 'bad': 1}` |

## Harder, optional

4. Change `check_data.py`, so that it also finds conversations with a wrong order: the first message must be from the user.
5. Save a dictionary with a tuple and a number as a key: `{1: (2, 3)}`. Load it again. What is different?
