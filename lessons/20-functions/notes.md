## 1. The question

You need the same calculation three times. Do you copy the lines? One copy is soon different from the others. Write the block once, and give it a name.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Define | `def` learns the function, the brackets run it | `def line():` and `line()` |
| 2. Input | A parameter gets its value in the call | `def greet(name):` |
| 3. Return | Give a result back to the program | `return total / count` |
| 4. Stop | `return` also ends the function | first the special cases |
| 5. Explain | A docstring says what comes back | `"""Return the average."""` |
| 6. Split | One function, one job | `clean`, `top_words` |

## 3. print or return?

```python
def average(numbers):
    return sum(numbers) / len(numbers)


result = average([1.0, 0.5, 0.75])
print(result, result * 100)  # 0.75 75.0
```

`print` is for people, and `return` is for the program. A function without `return` gives back `None`.

## 4. Two words

| Word | Meaning | In the example |
| --- | --- | --- |
| Parameter | The name in the definition | `numbers` |
| Argument | The value in the call | `[1.0, 0.5, 0.75]` |

## 5. In AI: a layer is a function

```python
def layer(x, weight, bias):
    return x * weight + bias


def relu(x):
    return max(0, x)


def network(x):
    x = relu(layer(x, 2, 1))
    return layer(x, 3, -4)


print(network(5))  # 29
```

The model learns the weights and the biases in the training. Without `relu`, two layers would only be one layer with other numbers.

## 6. How to split a problem

1. Say in one sentence what the program does.
2. Every "and" in the sentence is a place for a cut.
3. Give each part a name with a verb: `load`, `clean`, `count_words`.
4. Test each part alone, with a small example.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `average` without brackets | `average(losses)` |
| `print(total)` at the end of a function | `return total` |
| `clean(text)` and the result is lost | `text = clean(text)` |
| Calling a function above its `def` | `def` first, then the call |

## 8. Your turn

1. Turn degrees Celsius into Fahrenheit.
2. Write `accuracy(predictions, targets)`.
3. Find the longest word of a text, with two functions.

## 9. Check yourself

1. What does a function without `return` give back?
2. What happens after `return` in the same block?
3. What is the difference between `f` and `f()`?

## Answers

**Tasks:** 1. `return celsius * 9 / 5 + 32`. 2. Count the pairs from `zip` that are equal, and divide by `len(targets)`. 3. See `answers.py`.

**Check yourself:** 1. `None`. 2. Nothing, the function is finished. 3. `f` is the function, and `f()` calls it.

## Read more

- [Defining functions in the Python tutorial](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Docstring conventions, PEP 257](https://peps.python.org/pep-0257/)
