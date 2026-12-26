## 1. The question

You write `model.weight = ...`, and PyTorch notices a new parameter. What happens at the dot? And who checks the values?

## 2. The six steps

| Step | What we learn | Tool |
| --- | --- | --- |
| 1. property | A value that is calculated, and always right | `@property` |
| 2. Check it | Before it is saved | `@lr.setter` |
| 3. Where is it? | First the object, then the class, then the parents | `vars(a)` |
| 4. Not found | One last chance | `__getattr__` |
| 5. Every change | One method sees them all | `__setattr__` |
| 6. Parameters | An object that finds its parameters | the trick of PyTorch |

## 3. A property with a check

```python
class Trainer:
    def __init__(self, lr):
        self.lr = lr  # this also runs the setter

    @property
    def lr(self):
        return self._lr

    @lr.setter
    def lr(self, value):
        if value <= 0:
            raise ValueError(f"lr must be positive, not {value}")
        self._lr = value
```

The underscore in `_lr` means: please don't touch this from outside.

## 4. Two methods that look alike

| | `__getattr__` | `__setattr__` |
| --- | --- | --- |
| When? | Only when nothing was found | At every `=` |
| Must do | Return a value, or raise `AttributeError` | Really save the value |
| Danger | Hides typing mistakes | Calls itself forever |

The safe way to save in `__setattr__`: `object.__setattr__(self, name, value)`. After the next lesson, you will write `super().__setattr__(name, value)`.

## 5. In AI: what does PyTorch notice?

| Line in your model | Noticed? | Does it learn? |
| --- | --- | --- |
| `self.weight = nn.Parameter(...)` | Yes | Yes |
| `self.layer = nn.Linear(3, 2)` | Yes, with its own parameters | Yes |
| `self.scale = torch.ones(3)` | No | No |
| `self.more = [nn.Parameter(...)]` | No, it's only a list | No |
| `self.more = nn.ParameterList([...])` | Yes | Yes |

For values that belong to the model but should not learn, PyTorch has `register_buffer`.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `self.lr = value` in the setter | `self._lr = value` |
| `layer.size()` | `layer.size` |
| A property that takes 10 minutes | A normal method |
| `return None` in `__getattr__` | `raise AttributeError(name)` |

## 7. Your turn

1. An accuracy that is always right.
2. A dropout that is checked.
3. An object that you can lock.

## 8. Check yourself

1. Why does a property never get old?
2. `a.kind = "image"`: does this change the class?
3. Why do people need `nn.ModuleList`, and not a normal list?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. It is calculated again every time. 2. No, it puts a value into the object `a`. 3. PyTorch looks at the type of the value. A normal list is no module, so the layers inside are not found.

## Read more

- [property](https://docs.python.org/3/library/functions.html#property)
- [Descriptors: how properties work inside](https://docs.python.org/3/howto/descriptor.html)
- [PyTorch: nn.Module](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html)
