## 1. The question

A user types `" Great!"`. The program expects `"great"`. For us, it is the same word. For Python, it is not. How do we clean the text?

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. String | A row of characters | `len("tokenizer")` gives `9` |
| 2. Index | One character, counted from 0 | `word[0]`, `word[-1]` |
| 3. Slice | A part. The start is in, the stop is out. | `word[0:5]` gives `token` |
| 4. Methods | Clean the text | `strip`, `lower`, `replace` |
| 5. f-string | Put values into text | `f"Hello {name}"` |
| 6. Format | Choose how a number looks | `f"{loss:.3f}"` |

**The answer:**

```python
clean = answer.strip().lower().replace("!", "")
```

## 3. Index and slice

| Letter | t | o | k | e | n | i | z | e | r |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| From the start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| From the end | -9 | -8 | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

`word[:5]` starts at the beginning. `word[5:]` goes to the end. Together they are the whole word.

## 4. Useful methods

| Method | What it does | Result |
| --- | --- | --- |
| `" hi ".strip()` | Removes spaces on both sides | `"hi"` |
| `"Hi".lower()` | Small letters | `"hi"` |
| `"Hi".upper()` | Big letters | `"HI"` |
| `"a-b".replace("-", " ")` | Changes a part | `"a b"` |
| `"loss.csv".endswith(".csv")` | Checks the end | `True` |
| `"bat" in "batch"` | Is it inside? (an operator, not a method) | `True` |

A method gives back a **new** string. The old one does not change.

## 5. Formats

| Code | Result | Use |
| --- | --- | --- |
| `f"{0.123456:.3f}"` | `0.123` | Three digits after the point |
| `f"{0.9173:.1%}"` | `91.7%` | Percent |
| `f"{7000000000:,}"` | `7,000,000,000` | Big numbers |
| `f"{loss=}"` | `loss=0.123456` | Find mistakes |

## 6. In AI: a prompt template

```python
text = "I love this phone"
prompt = f"""Is this review positive or negative?
Review: {text}
Answer:"""
```

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `word[1]` for the first letter | `word[0]` |
| `answer.strip()` alone | `answer = answer.strip()` |
| `word[0] = "T"` | `word = "T" + word[1:]` |
| `"Hello {name}"` | `f"Hello {name}"` |

## 8. Your turn

1. Print the first three and the last three letters of `transformer`.
2. Clean `"  DUBAI  "`.
3. Print `step 1,500 | loss 0.0457` from `step = 1500` and `loss = 0.04567`.

## 9. Check yourself

1. How many letters are in `word[2:6]`?
2. Why does `answer.lower()` alone not change `answer`?
3. What does `f"{0.5:.0%}"` print?

## Answers

**Tasks:** 1. `print(word[:3], word[-3:])`. 2. `city.strip().lower()`. 3. `print(f"step {step:,} | loss {loss:.4f}")`.

**Check yourself:** 1. Four. 2. A string never changes. The method gives back a new one. 3. `50%`.

## Read more

- [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [f-strings in the Python tutorial](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
