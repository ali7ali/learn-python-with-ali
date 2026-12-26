## 1. The question

Every PyTorch model starts with `class MyModel(nn.Module):` and `super().__init__()`. What do the brackets mean, and what does `super` do?

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. A parent | The child takes over everything | `class LineModel(Model):` |
| 2. super | The parent does its part | `super().__init__(name)` |
| 3. Own version | The method of the child wins | `def predict(self, x):` |
| 4. Rules | What every child must write | `@abstractmethod` |
| 5. Who is asked? | The order of the classes | `LineModel.__mro__` |
| 6. Is or has? | Inheritance or composition | `self.model = model` |

## 3. The most important lines

```python
class Model:
    def __init__(self, name):
        self.name = name


class LineModel(Model):
    def __init__(self, name, weight):
        super().__init__(name)  # first the parent
        self.weight = weight  # then the child
```

## 4. Is a, or has a?

| Say the sentence | True? | So |
| --- | --- | --- |
| A line model is a model | Yes | Inheritance |
| A trainer is a model | No | |
| A trainer has a model | Yes | Composition: keep it in `self` |
| A network has layers | Yes | Composition |

If you are not sure, take composition. You can change one part without touching the others.

## 5. An abstract class

```python
from abc import ABC, abstractmethod


class Tokenizer(ABC):
    @abstractmethod
    def encode(self, text): ...

    def count(self, text):
        return len(self.encode(text))
```

You can't make an object from `Tokenizer`, and not from a child that forgets `encode`. Python stops you with a `TypeError`.

## 6. In AI: the shape of every PyTorch model

`network.py` is plain Python, but it has the same shape:

| Part | Where | Idea |
| --- | --- | --- |
| `__call__` starts `forward` | In the parent `Module` | Write it one time |
| `forward` | In every child | Own version |
| `self.layers` | In the network | Composition |

In real PyTorch, use `nn.Sequential` or `nn.ModuleList` for the layers, so that the parameters are found (lesson 42).

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| No `super().__init__()` | Write it as the first line |
| `class Trainer(Model):` | `self.model = model` |
| Another number of arguments in the child | Keep the same arguments |
| `if type(m) is LineModel:` | `m.predict(x)` |

## 8. Your turn

1. A dog that is an animal.
2. A rule for every activation function.
3. A history of losses: is a list, or has a list?

## 9. Check yourself

1. Parent and child both have `predict`. Which one runs for a child?
2. What is missing, if you forget `super().__init__()`?
3. A car and an engine: is a, or has a?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. The one from the child. 2. Everything that the init of the parent saves. 3. A car has an engine: composition.

## Read more

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [abc: abstract base classes](https://docs.python.org/3/library/abc.html)
