## 1. The question

Many classes only hold some values. Can Python write the boring part? Yes, with one decorator.

## 2. The six steps

| Step | What we learn | Tool |
| --- | --- | --- |
| 1. dataclass | init, repr and equal for free | `@dataclass` |
| 2. Defaults | And the trap with lists | `field(default_factory=list)` |
| 3. Fixed | Nobody can change it | `frozen=True`, `replace` |
| 4. Checked | Bad values stop early | `__post_init__` |
| 5. enum | Only a few choices | `StrEnum` |
| 6. Protocol | What can an object do? | `Protocol` |

## 3. A config that is fixed and checked

```python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Config:
    layers: int = 2
    width: int = 128
    heads: int = 4
    lr: float = 0.001

    def __post_init__(self):
        if self.width % self.heads != 0:
            raise ValueError(f"width {self.width} can't be split into {self.heads} heads")


faster = replace(Config(), lr=0.1)
```

`replace` makes a new object, so the check runs again.

## 4. Which one do I take?

| You have | Take |
| --- | --- |
| Values that belong together | `@dataclass` |
| Settings that must not change | `@dataclass(frozen=True)` |
| Two values, returned from a function | A tuple is enough |
| Keys that you don't know before | A dictionary |
| A few allowed values | `StrEnum` |
| Mostly behavior | A normal class |

## 5. Abstract class, or protocol?

| | Abstract class (lesson 43) | Protocol |
| --- | --- | --- |
| Must inherit? | Yes | No |
| Can share code? | Yes | Better not |
| Who checks? | Python, when you make the object | mypy, before you start |
| Good for | Your own family of classes | Objects from other people |

## 6. In AI: one config for each experiment

`experiments.py` uses the numbers of the small GPT-2. `replace` changes two values, and `asdict` with `json.dumps` writes the config as one line. Save this line next to each result.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `layers = 2` without a type hint | `layers: int = 2` |
| You trust the type hints | Run mypy, and check the meaning in `__post_init__` |
| `config.lr = 0.1` on a frozen object | `replace(config, lr=0.1)` |
| A dataclass with 30 methods | A normal class |

## 8. Your turn

1. A book with a title and pages.
2. A config with an enum, saved as JSON.
3. A protocol for everything that can speak.

## 9. Check yourself

1. Why is `losses: list[float] = []` not allowed?
2. Does `Config(layers="two")` give an error?
3. `ByteTokenizer` doesn't inherit from `Tokenizer`. Why does mypy accept it?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. All objects would share one list. 2. Not when the program runs. mypy finds it. 3. It has the method `encode` with the right types, and a protocol asks for nothing else.

## Read more

- [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [enum](https://docs.python.org/3/howto/enum.html)
- [Protocols](https://typing.python.org/en/latest/spec/protocol.html)
