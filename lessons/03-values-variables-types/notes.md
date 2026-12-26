## 1. The question

This program asks for a number and doubles it. We type 32, and Python answers 3232. There is no error message. Why?

```python
batch_size = input("Batch size: ")
print("Doubled:", batch_size * 2)
```

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Value | A value is one piece of data. We use five kinds. | `32` `0.001` `"cat"` `True` `None` |
| 2. Name | A variable is a name that points to a value. | `batch_size = 32` |
| 3. Move | `=` makes a name point to another value. Other names do not change. | `a = 7` |
| 4. Type | The type belongs to the value. It decides what `+` and `*` do. | `"32" * 2` gives `3232` |
| 5. Convert | `int`, `float` and `str` give you a new value of that type. | `int("32")` gives `32` |
| 6. Fix | Convert what was typed in before you calculate. | `int(input("Batch size: "))` |

**The answer:** `input` always returns a string. With a string, `*` repeats. So Python repeated `"32"` and did not double a number.

## 3. The five kinds of values

| Type | Used for | Example in an AI project |
| --- | --- | --- |
| `int` | Whole numbers | `batch_size = 32` |
| `float` | Numbers with a decimal point | `learning_rate = 0.001` |
| `str` | Text, called a string | `model_name = "tiny-model"` |
| `bool` | `True` or `False` | `shuffle = True` |
| `NoneType` | `None`: no value yet | `checkpoint = None` |

## 4. Two names, one value

```python
a = 5
b = a
a = 7
print(b)  # 5
```

`b = a` makes `b` point to the same value as `a`. It does not connect `b` with the name `a`. When `a` moves to 7, `b` still points to 5.

`steps = steps + 1` works in the same way. Python calculates the right side first, and then it moves the name.

## 5. Three surprises

| Code | Result | Why |
| --- | --- | --- |
| `int(3.9)` | `3` | It cuts, it does not round. |
| `int("3.9")` | `ValueError` | The string is not a whole number. |
| `bool("False")` | `True` | Any string that is not empty is `True`. |

## 6. Common mistakes

| Mistake | The fix |
| --- | --- |
| Calculating with typed input | `int(input("Age: "))` |
| Joining a string and a number: `"Epoch " + 5` | `"Epoch " + str(5)` |
| Reading a word with `bool(answer)` | `answer == "True"` |
| Using the name of a tool, such as `str = "hello"` | Choose another name: `greeting = "hello"` |

## 7. Your turn

1. Which type is `"3.14"`? Run `print(type("3.14"))`.
2. `a = 10`, `b = a`, `a = 20`. What does `print(b)` show?
3. `print("99" + 1)` stops with an error. Make it print 100.

Hints and two harder tasks are in `task.md`.

## 8. Check yourself

1. What is the difference between `=` and `==`?
2. Why is `"2" + "2"` not 4?
3. What does `int(7.99)` return?
4. A settings file contains the word `False`. Why is `bool` the wrong tool to read it?

## Answers

**Tasks:** 1. `<class 'str'>`. 2. `10`. 3. `print(int("99") + 1)`.

**Check yourself:** 1. `=` makes a name point to a value. `==` asks if two values are equal. 2. Both are strings, so `+` joins them and gives `22`. 3. `7`. 4. The string `"False"` is not empty, so `bool` returns `True`.

## Read more

- [The Python tutorial, chapter 3](https://docs.python.org/3/tutorial/introduction.html)
- [Built-in types in the Python documentation](https://docs.python.org/3/library/stdtypes.html)
- [Think Python, 3rd edition](https://allendowney.github.io/ThinkPython/), free to read online
