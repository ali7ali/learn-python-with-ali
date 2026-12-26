## 1. The question

A training has many rounds. How do we write one hundred rounds without one hundred lines?

```python
for i in range(1, 101):
    print("Round", i)
```

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. for | One round for each thing | `for letter in "cat":` |
| 2. range | Python counts, and starts at 0 | `range(3)` gives 0, 1, 2 |
| 3. Steps | Start, stop, step. The stop is not included. | `range(2, 10, 3)` gives 2, 5, 8 |
| 4. Collect | Start before, add inside, use it after | `total += number` |
| 5. enumerate | The position and the value | `for position, letter in enumerate("cat"):` |
| 6. zip | Two things side by side | `for answer, guess in zip(answers, guesses):` |

## 3. The most important pattern

```python
total = 0  # 1. start before the loop
for number in range(1, 101):
    total += number  # 2. add inside the loop
print("Sum:", total)  # 3. use it after the loop
```

`total += number` is short for `total = total + number`. There are also `-=`, `*=` and `/=`.

## 4. Accuracy with zip

```python
answers = "10110"
guesses = "10010"
correct = 0
for answer, guess in zip(answers, guesses):
    if answer == guess:
        correct += 1
print("Accuracy:", correct / len(answers))  # 0.8
```

`zip` stops at the end of the shorter side, without a message. If both sides must have the same length, write `zip(answers, guesses, strict=True)`. Then you get an error when they are different.

## 5. In AI: epochs and batches

```python
for epoch in range(1, 3):
    for start in range(0, images, batch_size):
        ...  # the model learns from one batch here
```

An **epoch** is one full round through the training data. A **batch** is one small group of examples. The inner loop runs completely in every round of the outer loop.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `range(1, 100)` ends at 99 | `range(1, 101)` |
| `total = 0` inside the loop | Write it before the loop |
| `print(total)` inside the loop | Remove the spaces before it |
| `for i in 10:` | `for i in range(10):` |

## 7. Your turn

1. Count down from 5 to 1, and then print `Start!`.
2. Count the letter `e` in `"the model reads the text"`.
3. Print the position of every wrong guess.

## 8. Check yourself

1. Which numbers does `range(4)` give?
2. How many rounds does `for i in range(0, 10, 5):` have?
3. An outer loop has 3 rounds, and an inner loop has 4. How often does the inner block run?

## Answers

**Tasks:** 1. `for i in range(5, 0, -1):`. 2. `5`. 3. Position `2`.

**Check yourself:** 1. 0, 1, 2, 3. 2. Two rounds, with 0 and 5. 3. 12 times.

## Read more

- [for statements and range in the Python tutorial](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [enumerate](https://docs.python.org/3/library/functions.html#enumerate) and [zip](https://docs.python.org/3/library/functions.html#zip)
