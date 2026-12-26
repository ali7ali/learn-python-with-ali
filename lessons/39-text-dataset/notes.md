## 1. The question

You have messy text files, and you want to train a model. How do you turn them into a clean dataset, with one command, and always in the same way?

## 2. The six steps

| Step | What we do | From lesson |
| --- | --- | --- |
| 1. Look | A project with three modules | 27, 28 |
| 2. Clean | Letters, tags, addresses, spaces | 30, 32 |
| 3. Duplicates | Each text only once | 17 |
| 4. Split | Fair and repeatable | 29 |
| 5. The tool | Files, options, a log, JSON Lines | 29, 31, 33, 37 |
| 6. Tests | And a surprise | 34 |

## 3. The project

| File | Job |
| --- | --- |
| `raw/` | The messy files. We never change them |
| `src/textset/clean.py` | Works on one text |
| `src/textset/dataset.py` | Works on all the texts |
| `src/textset/cli.py` | Options, files, results |
| `tests/test_textset.py` | 10 tests |

Start it in the folder `39-text-dataset`:

```
uv run textset raw out
uv run pytest
```

## 4. A split that stays the same

```python
def is_test(text: str, percent: int) -> bool:
    data = text.lower().encode("utf-8")
    number = int(hashlib.sha256(data).hexdigest(), 16)
    return number % 100 < percent
```

| Way | New texts come | Is an old text still on its side? |
| --- | --- | --- |
| Mix by luck, then cut | The luck changes | No |
| The hash of the text decides | Nothing changes for the old ones | Yes |

We don't use the function `hash` of Python, because for strings it gives other numbers at every start.

## 5. The surprise

The first version counted words with `split()`. So `Home | Books | Contact` had five words, and it came into the dataset. All the tests passed. We found it only because we opened the file. Now we count with `\w+`, and there is a test for it.

The rule: for each bug, first write a test that fails. Then repair it.

## 6. In AI: the real ones

| Our tool | Large projects |
| --- | --- |
| 3 files | Billions of web pages |
| At least 5 words | Many rules, and small models that judge the quality |
| Exact copies | Also texts that are almost the same |
| Email addresses | More private data, licences, and rights |

Two teams that publish their data and their code: [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb) and [Dolma](https://github.com/allenai/dolma).

Only use texts that you are allowed to use. Old books without copyright are a good start: [Project Gutenberg](https://www.gutenberg.org).

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| You don't look at the data | Read at least 20 examples |
| First split, then duplicates | First duplicates, then split |
| You change the raw files | Write into another folder |
| No numbers | `stats.json` |

## 8. Your turn

1. Use the tool with your own texts. What did it miss?
2. Add an option `--min-words`.
3. Hide links too. Write the test first.

## 9. Check yourself

1. Why do we remove duplicates before the split?
2. Why don't we split by luck?
3. Which module could you use in another project, without changing it?

## Answers

**Tasks:** see `answers.md`.

**Check yourself:** 1. Otherwise, a copy of a training text can be in the test. 2. With new texts, the luck changes, and old test texts come into the training. 3. `clean.py` and `dataset.py`: they know nothing about files.

## Read more

- [hashlib](https://docs.python.org/3/library/hashlib.html)
- [The FineWeb blog: how to make a large text dataset](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1)
