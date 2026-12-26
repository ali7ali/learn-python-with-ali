## 1. The question

A chatbot writes its answer piece by piece. Nobody knows before how long it will be. How does the program know when to stop?

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. while | Repeats as long as the condition is true | `while loss > 0.1:` |
| 2. Change | One line must bring us closer to the end | `loss = loss / 2` |
| 3. break | Leaves the loop at once | `if answer.isdigit(): break` |
| 4. continue | Goes to the next round | `if letter == "-": continue` |
| 5. Endless | Often a condition that is never reached | `while steps != 5:` in steps of 2 |
| 6. Choose | `for`: I know the rounds. `while`: I wait for something. | |

**The answer:** the loop stops when the model writes a special **stop token**, or when the reply reaches a maximum length.

## 3. Ask until the answer is good

```python
while True:
    answer = input("How many images? ")
    if answer.isdigit():
        break
    print("Please type a whole number.")
```

`isdigit` is a simple check for whole numbers. It does not accept `-5` or `3.5`. Later, in the lesson about exceptions, you learn a better way.

## 4. A pretend chatbot

```python
prepared = "I am a tiny chatbot.|This part is never shown."
max_tokens = 50
position = 0
reply = ""
while len(reply) < max_tokens:  # stop 2: the maximum length
    token = prepared[position]
    if token == "|":  # stop 1: the stop token
        break
    reply += token
    position += 1
print(reply)
```

In a real chatbot, a model calculates the next token. The loop has the same shape.

## 5. Common mistakes

| Mistake | Fix |
| --- | --- |
| Nothing changes inside the loop | Add the line, such as `count -= 1` |
| `while steps != 5:` | `while steps < 5:` |
| `break` is not inside the `if` | Move it to the right |
| `while` for a known number of rounds | `for i in range(10):` |

A program does not end? Press Ctrl + C.

## 6. Your turn

1. Double 1 until it is bigger than 1000. How many rounds?
2. Repair the endless loop.
3. Print `"deep learning"` without the space.

## 7. Check yourself

1. How often does `while False:` run its block?
2. What is the difference between `break` and `continue`?
3. Read every line of a file: `for` or `while`?

## Answers

**Tasks:** 1. 10 rounds, the number is 1024. 2. Add `count -= 1` inside the loop. 3. `if letter == " ": continue`.

**Check yourself:** 1. Never. 2. `break` leaves the loop, `continue` goes to the next round. 3. `for`, because you go through a known thing.

## Read more

- [while in the Python tutorial](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming)
- [break and continue in the Python tutorial](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements)
