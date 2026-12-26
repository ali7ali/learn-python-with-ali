# Lesson 39: answers

## Task 1

There is no single right answer. Typical things that the tool misses: advertisements with more than five words, lists of links, texts that are cut in the middle, and the same text with one other word.

```
uv run textset my_texts out
```

## Task 2: an option for the shortest text

Three changes in `cli.py`. In `main`:

```python
parser.add_argument("--min-words", type=int, default=5, help="shortest text")
...
stats = build(options.raw, options.out, options.test, options.min_words)
for name, value in stats.items():
    print(f"{name:<11}{value:>5}")
```

And in `build`:

```python
def build(raw: Path, out: Path, percent: int, min_words: int) -> dict[str, int]:
    ...
    texts += paragraphs(path.read_text(encoding="utf-8"), min_words)
```

With `uv run textset raw out --min-words 11`, you see 9 paragraphs and 1 duplicate.

## Task 3: hide links

First the test, one more case in `test_clean`:

```python
(("See https://example.com", "See <LINK>"),)
```

It fails. Then the change in `clean.py`:

```python
LINK = re.compile(r"https?://\S+")
...
text = LINK.sub("<LINK>", text)
```

Now 11 tests pass. One question is left: a full stop at the end of a link belongs to the sentence, but our pattern takes it too. Would you write a test for that?
