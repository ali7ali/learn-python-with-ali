## 1. The question

A model has 100 percent in a test. Had it already seen the questions?

```python
seen = set(train) & set(test)
```

If `seen` is not empty, there is **data leakage**: test data was also in the training data.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Unique | A set keeps every value only once. It has no order. | `set(labels)` |
| 2. Compare | In both, or only in the first | `a & b`, `a - b` |
| 3. Speed | `in` is very fast for sets and dictionaries | `5 in numbers` |
| 4. Count | A dictionary that counts | `Counter(labels)` |
| 5. Group | A dictionary with a standard value | `defaultdict(list)` |
| 6. Choose | The right container for the job | see below |

`a | b` puts two sets together. Every value is in the result only once.

## 3. Which container?

| You need | Take |
| --- | --- |
| Many values, and the order matters | `list` |
| A few parts that never change | `tuple` |
| Look something up | `dict` |
| Unique values, or often the question "is it in there?" | `set` |
| How often is it there? | `Counter` |
| Sort things into groups | `defaultdict(list)` |

## 4. Count and group

```python
from collections import Counter, defaultdict

counts = Counter(["cat", "dog", "cat"])
print(counts["cat"], counts["bird"])  # 2 0
print(counts.most_common(1))  # [('cat', 2)]

groups = defaultdict(list)
for file, label in [("a.png", "cat"), ("b.png", "dog")]:
    groups[label].append(file)
```

A Counter gives 0 for something that it does not know. A normal dictionary gives a `KeyError`.

## 5. Why a set is so fast

A list has to look at every value. A set calculates from the value itself where it has to look. We searched for a missing number among one million numbers:

| Container | Time for one search |
| --- | --- |
| list | about 6 milliseconds |
| set | about 0.00002 milliseconds |

Your computer will show other times. Run `speed.py`.

## 6. In AI: four questions before the training

| Question | Code |
| --- | --- |
| Are there duplicates? | `len(texts) - len(set(texts))` |
| Is test data in the training data? | `set(train) & set(test)` |
| Are the labels in balance? | `Counter(labels)` |
| Which tokens are common? | `Counter(text.split())` |

A set only finds texts that are exactly the same. One other letter, and it is a new text.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `seen = {}` is a dictionary | `seen = set()` |
| `unique[0]` | `sorted(unique)[0]` |
| `seen.append(5)` | `seen.add(5)` |
| `if groups["bird"]:` makes a new key | `if "bird" in groups:` |

## 8. Your turn

The text is `"the cat and the dog and the bird"`.

1. How many different words are in it?
2. Which two words are the most common?
3. Group `cat`, `bird`, `dog` and `fish` by their length.

## 9. Check yourself

1. What is `len(set("banana"))`?
2. `{1, 2, 3} & {3, 4}` gives what?
3. Why does the order of a printed set sometimes change?

## Answers

**Tasks:** 1. `5`. 2. `the` with 3, `and` with 2. 3. `{3: ['cat', 'dog'], 4: ['bird', 'fish']}`.

**Check yourself:** 1. `3`: b, a and n. 2. `{3}`. 3. A set has no order, and for strings Python mixes it anew in every run.

## Read more

- [Sets in the Python tutorial](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [collections: Counter and defaultdict](https://docs.python.org/3/library/collections.html)
