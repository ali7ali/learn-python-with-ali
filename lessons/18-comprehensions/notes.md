## 1. The question

Can you read this line?

```python
to_id = {char: i for i, char in enumerate(chars)}
```

It is a normal loop that builds a dictionary, only shorter.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. List | What goes in, and where it comes from | `[word.lower() for word in words]` |
| 2. Filter | An `if` at the end: the list gets shorter | `[x for x in losses if x < 0.5]` |
| 3. Either | `if` and `else` in front: the length stays | `["good" if x < 0.5 else "bad" for x in losses]` |
| 4. Dict, set | Curly brackets, with or without a colon | `{word: len(word) for word in words}` |
| 5. Table | A new row in every round | `[[0, 0, 0] for _ in range(2)]` |
| 6. Stop | Clear code is better than short code | a normal loop |

## 3. From a loop to one line

```python
clean = []
for word in words:
    clean.append(word.lower())

clean = [word.lower() for word in words]  # the same
```

Read the `for` part first, and then go back to the beginning.

## 4. One line, or a normal loop?

| One line | A normal loop |
| --- | --- |
| One loop, and maybe one `if` | Several steps in each round |
| You build a list, a dictionary or a set | You print, or change other things |
| You can read it out loud | You need `break` |

## 5. In AI: a complete tokenizer

```python
text = "hello world"
chars = sorted(set(text))
to_id = {char: i for i, char in enumerate(chars)}
to_char = {i: char for char, i in to_id.items()}

ids = [to_id[char] for char in "hello"]
print(ids)  # [3, 2, 4, 4, 5]
print("".join([to_char[i] for i in ids]))  # hello
```

`"".join(...)` makes one string from many pieces. The text before the dot goes between the pieces: `"-".join(["a", "b"])` gives `a-b`.

## 6. Good to know: no list needed

Inside a function like `sum`, `min` or `max`, you can leave the square brackets out:

```python
print(sum(loss < 0.5 for loss in losses))  # counts the good ones
```

`True` counts as 1, and `False` as 0. This form is called a generator expression. You learn more about it in part 4.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `[x for x in a if x > 0 else 0]` | `[x if x > 0 else 0 for x in a]` |
| `[print(x) for x in a]` | A normal loop |
| `good = x for x in a` | `good = [x for x in a]` |
| Three loops in one line | A normal loop |

## 8. Your turn

1. The squares of the numbers 1 to 5.
2. Keep only the Python files: `["train.py", "data.csv", "model.py", "notes.md"]`.
3. Turn `{"the": 0, "cat": 1, "sat": 2}` around.

## 9. Check yourself

1. What does `[n * 2 for n in [1, 2, 3]]` give?
2. What does `[n for n in range(6) if n % 2 == 0]` give?
3. What is the difference between `{n for n in a}` and `[n for n in a]`?

## Answers

**Tasks:** 1. `[number**2 for number in range(1, 6)]`. 2. `[file for file in files if file.endswith(".py")]`. 3. `{number: word for word, number in vocab.items()}`.

**Check yourself:** 1. `[2, 4, 6]`. 2. `[0, 2, 4]`. 3. The first one is a set: every value only once, and no order.

## Read more

- [List comprehensions in the Python tutorial](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [str.join](https://docs.python.org/3/library/stdtypes.html#str.join)
