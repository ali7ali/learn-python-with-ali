## 1. The project

The program reads 64 names, counts, and writes new ones. It uses no AI library.

```
['filena', 'emia', 'harada', 'semarta', 'sara', 'ja', 'cleomar', 'na']
7 of 8 are new
```

## 2. The plan

1. **Pairs:** cut a name into pairs of letters. A dot marks the start and the end.
2. **Count:** which letter follows which, in all names?
3. **Chances:** each count divided by the total.
4. **Choose:** take one letter, with weights.
5. **Generate:** choose, add, and repeat until the dot comes.
6. **Judge:** are the names new, and better than pure luck?

## 3. The training

```python
counts = defaultdict(Counter)
for name in NAMES:
    letters = "." + name + "."
    for first, second in zip(letters, letters[1:]):
        counts[first][second] += 1
```

`zip(letters, letters[1:])` puts every letter next to the one that follows. Python also has a ready tool for this: `itertools.pairwise(letters)`.

After the letter `a`:

| Next | Count | Chance |
| --- | --- | --- |
| end of the name | 41 | 50% |
| r | 15 | 18% |
| n | 8 | 10% |
| m | 5 | 6% |
| all others | 13 | 16% |

A list of all options with their chances is called a **probability distribution**.

## 4. The generator

```python
letter = "."
name = ""
while True:
    row = counts[letter]
    letter = random.choices(list(row), weights=list(row.values()))[0]
    if letter == ".":
        break
    name += letter
```

`random.seed(13)` gives the same luck in every run. Remove this line, and you get new names each time.

## 5. Is it any good?

| Version | Names |
| --- | --- |
| Pure luck, `without_counts.py` | grrwe, fdftd, nfhlv, pahdw |
| Looks back 1 letter, `generate.py` | filena, emia, harada, cleomar |
| Looks back 2 letters, `two_letters.py` | elina, simara, bentina, mila |

Why not look back 20 letters? Then almost every combination is new, and there are no counts for it. Neural networks solve this problem.

## 6. The same idea, much bigger

| | Our program | A language model |
| --- | --- | --- |
| One piece is | a letter | a token |
| It looks back | 1 letter | thousands of tokens |
| The chances come from | counting | a neural network |
| Then | choose, and repeat | choose, and repeat |

A model that counts pairs is called a **bigram model**. Models that count longer pieces are called **n-gram models**. You meet them again in the AI course.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| No dots around the name | `"." + name + "."` |
| Always the most likely letter | `random.choices` with weights |
| `random.choices(list(row))` | Add `weights=list(row.values())` |
| Only looking at your own result | Compare it with a simple version |

## 8. Your turn

1. Take other training data: cities, animals, or your own list.
2. Let every name start with a letter that you choose.
3. Keep only new names with 4 to 9 letters.

Harder: look back at two letters. Compare the results.

## Read more

- [random.choices](https://docs.python.org/3/library/random.html#random.choices)
- [N-gram language models, chapter 3 of Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)
