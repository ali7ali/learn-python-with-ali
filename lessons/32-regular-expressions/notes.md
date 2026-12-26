## 1. The question

How do you find all the numbers, names or addresses in a wild text? With a pattern. The small language for patterns is called regular expressions, or regex.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Find | A kind of character | `\d` is a digit |
| 2. How many | One, many, or none | `\d+` is a whole number |
| 3. Sets | Your own list of characters | `[A-Z][a-z]+` |
| 4. Groups | Take out the parts | `loss (\d+\.\d+)` |
| 5. Replace | Clean a text | `re.sub(r"\s+", " ", text)` |
| 6. Greedy | As much, or as little as possible | `.*` and `.*?` |

## 3. The signs

| Sign | Meaning |
| --- | --- |
| `\d` | A digit |
| `\w` | A letter, a digit, or `_` |
| `\s` | A space, a tab, a new line |
| `\D`, `\W`, `\S` | The opposite: everything else |
| `.` | Any character, but not a new line |
| `[abc]`, `[a-z]` | One of these characters |
| `[^abc]` | None of these characters |
| `^` and `$` | The start and the end of the text |
| `+` | One or more |
| `*` | None or more |
| `?` | None or one |
| `{4}`, `{2,5}` | Exactly 4, from 2 to 5 |
| `( )` | A group: I want this part |
| `(?P<name> )` | A group with a name |

A straight line between two patterns means "or".

## 4. The functions

| Function | Gives you |
| --- | --- |
| `re.findall(pattern, text)` | A list with all places |
| `re.search(pattern, text)` | The first place, or `None` |
| `re.sub(pattern, new, text)` | A new text |
| `re.compile(pattern)` | A finished pattern, for many texts |

```python
match = re.search(r"loss (?P<loss>\d+\.\d+)", line)
if match is not None:
    print(float(match["loss"]))
```

## 5. In AI: cut a text into pieces

`tokenize_text.py` cuts a text into words and signs, and nothing is lost. The space belongs to the next word. The tokenizer of GPT-2 starts with a pattern like this one. After that, it joins or splits the pieces into tokens.

## 6. Good to know

- Build a pattern in small pieces, and try it after each piece. The website [regex101](https://regex101.com) shows what each part does. Choose "Python" there, and don't paste private data.
- In Python, `\d` and `\w` know all languages. `\w` finds Arabic and Chinese letters too.
- No simple pattern finds every email address. For private data in real projects, use a tested tool.
- For whole web pages, use a library that understands HTML.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `r"3.14"` also finds `3x14` | `r"3\.14"` |
| Using the result of `search` without a check | `if match is not None:` |
| `re.match` looks only at the start | `re.search` |
| A pattern for a fixed word | `"cat" in text` |

## 8. Your turn

1. Find all hashtags.
2. Hide phone numbers, but not short numbers.
3. Read the step and the loss from a log.

## 9. Check yourself

1. What does `\d{4}` find?
2. Why do we write an `r` in front of the string?
3. What is the difference between `.*` and `.*?`

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Exactly four digits, for example a year. 2. So that Python does not touch the backslash. 3. The first one takes as much as possible, and the second one as little as possible.

## Read more

- [Python: Regular expression HOWTO](https://docs.python.org/3/howto/regex.html)
- [re](https://docs.python.org/3/library/re.html)
