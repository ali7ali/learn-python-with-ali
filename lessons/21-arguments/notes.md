## 1. The question

What does `train(10, 0.1, 64)` mean? With names, you can read it: `train(epochs=10, lr=0.1, batch_size=64)`.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Names | Keyword arguments, in any order | `train(10, lr=0.1)` |
| 2. Defaults | Values that you can skip | `def train(epochs, lr=0.01):` |
| 3. Trap | Never a list or a dictionary as a default | `history=None` |
| 4. Many | One star packs values into a tuple | `def average(*numbers):` |
| 5. Options | Two stars pack names into a dictionary | `def log(step, **values):` |
| 6. Unpack | In the call, the stars take things apart | `train(5, **config)` |

## 3. The famous trap

```python
def add_loss(loss, history=[]):  # wrong: one list for all calls
    history.append(loss)
    return history


def add_loss(loss, history=None):  # right: a new list for each call
    if history is None:
        history = []
    history.append(loss)
    return history
```

Python makes the default value only once, when it reads the `def` line.

## 4. The stars

| Place | One star | Two stars |
| --- | --- | --- |
| In the `def` | Pack values into a tuple | Pack names into a dictionary |
| In the call | Unpack a list or tuple | Unpack a dictionary |

The usual names are `*args` and `**kwargs`. The stars do the work, not the names.

## 5. In AI: one function, many experiments

```python
def train(epochs, *, lr=0.01, batch_size=32, name="test"):
    print(f"{name}: {epochs} epochs, lr {lr}, batches of {batch_size}")


BASE = {"epochs": 5, "batch_size": 64}
for lr in [0.1, 0.01, 0.001]:
    config = {**BASE, "lr": lr, "name": f"lr-{lr}"}
    train(**config)
```

After a single star, every argument needs its name. This is called keyword-only.

## 6. Good to know: the slash

In the help of some functions, you see a slash, for example `len(obj, /)`. Everything before the slash works only by position, not by name.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `train(lr=0.1, 10)` | `train(10, lr=0.1)` |
| `def add(x, items=[]):` | `def add(x, items=None):` |
| `train(10, learning_rate=0.1)` | Look up the right name: `lr` |
| `train(5, config)` | `train(5, **config)` |

## 8. Your turn

1. Build a prompt, with default values for the language and the number of words.
2. `spread(3, 9, 4)`: the largest minus the smallest value.
3. Repair `def add_word(word, words=[]):`.

## 9. Check yourself

1. `def f(a, b=2): return a + b`. What does `f(1)` give? And `f(1, b=5)`?
2. What type does `numbers` have in `def f(*numbers):`?
3. What does `print(*[1, 2, 3])` show?

## Answers

**Tasks:** 1. `def make_prompt(question, language="English", words=50):`. 2. `return max(numbers) - min(numbers)`. 3. `words=None`, and then `if words is None: words = []`.

**Check yourself:** 1. `3` and `6`. 2. A tuple. 3. `1 2 3`, three values instead of one list.

## Read more

- [More on defining functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)
- [AdamW in PyTorch](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html): a real function call with many arguments, and a star
