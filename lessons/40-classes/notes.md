## 1. The question

A model is some numbers, and functions that use them. How do you put both into one thing? With a class, your own type.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. class | A plan for objects | `class Model:` |
| 2. self | The object before the dot | `self.weight = weight` |
| 3. Methods | Functions that belong to an object | `first.predict(10)` |
| 4. The same? | Two names, one object | `copy is first` |
| 5. Shared? | In the class, or in `self` | `self.history = []` |
| 6. Look inside | What does it hold? | `vars(first)` |

## 3. The most important lines

```python
class Model:
    def __init__(self, weight, bias):
        self.weight = weight
        self.bias = bias

    def predict(self, x):
        return self.weight * x + self.bias


first = Model(2, 1)
print(first.predict(10))  # 21
```

`first.predict(10)` is the same as `Model.predict(first, 10)`. The object before the dot becomes `self`.

## 4. Words

| Word | Meaning |
| --- | --- |
| Class | The plan |
| Object, or instance | One thing made from the plan |
| Attribute | A value of an object: `first.weight` |
| Method | A function in a class |
| `__init__` | Fills a new object. Python calls it for you |

## 5. Shared, or own?

| Where | How often does it exist? | Good for |
| --- | --- | --- |
| Directly in the class | Once, for all objects | Things that never change |
| In `__init__`, with `self` | Once for each object | Lists, weights, results |

## 6. In AI: an object that learns

`line_model.py` has four points of the line y = 2x + 1. The model starts with zero for both values. After 200 rounds, the weight is 2.00 and the bias is 1.00. The weights live in the object, and training changes them. That is the shape of every model.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `def predict(x):` | `def predict(self, x):` |
| `weight = weight` in `__init__` | `self.weight = weight` |
| `history = []` in the class | `self.history = []` in `__init__` |
| `model = Model` | `model = Model(2, 1)` |

## 8. Your turn

1. An average that grows with every value.
2. A vocabulary: every new word gets the next number.
3. Count how many robots were made.

## 9. Check yourself

1. What is `self` in `second.predict(10)`?
2. When is a value in the class shared by all objects a good idea?
3. Why is `Model(1, 1) == Model(1, 1)` false?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. The object `second`. 2. When it is the same for all, and never changes. 3. Without `__eq__`, Python only checks if both are the same object. The next lesson changes that.

## Read more

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
