## 1. The question

A language model can only calculate with numbers. How do we find the number of a word, without searching through a long list?

```python
vocab = {"the": 0, "cat": 1, "sat": 2}
print(vocab["cat"])  # 1
```

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Look up | Key in, value out | `vocab["cat"]` |
| 2. Missing | Ask first, or choose what comes back | `"dog" in vocab`, `vocab.get("dog", -1)` |
| 3. Change | A new key adds a pair, a known key changes it | `vocab["dog"] = 3`, `vocab.pop("sat")` |
| 4. Loop | Keys and values together | `for name, price in prices.items():` |
| 5. Nest | A dictionary inside a dictionary | `config["training"]["lr"]` |
| 6. Build | Every new word gets the next number | `vocab[word] = len(vocab)` |

## 3. Brackets or get?

| The key | Use | If it is missing |
| --- | --- | --- |
| must be there | `vocab["dog"]` | `KeyError`, so you see the mistake at once |
| could be missing | `vocab.get("dog")` | `None` |
| could be missing, and you have a good standard value | `vocab.get("dog", 0)` | `0` |

## 4. What can be a key?

Things that can't change: strings, numbers, and tuples of them. A list can't be a key. Every key is there only once. The pairs keep the order in which you added them.

## 5. Build a vocabulary

```python
text = "the cat sat on the mat"
vocab = {}
for word in text.split():
    if word not in vocab:
        vocab[word] = len(vocab)
print(vocab)  # {'the': 0, 'cat': 1, 'sat': 2, 'on': 3, 'mat': 4}
```

`split()` cuts a string at the spaces, and gives a list of words.

## 6. In AI: the tokenizer

```python
ids = []
for word in "the dog sat".split():
    ids.append(vocab.get(word, vocab["<unk>"]))
```

A word that is not in the vocabulary gets the number of `<unk>`, which is short for unknown. Real models use pieces of words, so almost nothing is unknown.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `vocab["dog"]` when the key could be missing | `vocab.get("dog")` |
| `for k, v in vocab:` | `for k, v in vocab.items():` |
| `{[1, 2]: 5}` | `{(1, 2): 5}` |
| `for k in d: d.pop(k)` | `for k in list(d): d.pop(k)` |

A dictionary is mutable, like a list. `b = a` makes no copy. See lesson 14.

## 8. Your turn

1. Build a phone book, and handle an unknown name.
2. Count how often each letter is in `banana`.
3. Find the experiment with the smallest loss.

## 9. Check yourself

1. `d = {"a": 1}`. What does `d.get("b", 0)` give?
2. What does a loop over a dictionary give you, without `items`?
3. `d = {}`, `d["x"] = 1`, `d["x"] = 2`. What is `len(d)`?

## Answers

**Tasks:** 1. `phones.get("Ali", "unknown")`. 2. `{'b': 1, 'a': 3, 'n': 2}`. 3. `adam 0.31`.

**Check yourself:** 1. `0`. 2. The keys. 3. `1`, because the key is there only once.

## Read more

- [Dictionaries in the Python tutorial](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [All the methods of dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)
