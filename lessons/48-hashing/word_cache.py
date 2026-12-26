"""A tokenizer splits each word only once. Run: uv run word_cache.py"""

from functools import lru_cache

PIECES = {"token", "izer", "ing", "s", "the", "cat", "sleep"}


@lru_cache(maxsize=10_000)
def split_word(word):
    """Take the longest piece from the left, again and again."""
    pieces = []
    while word:
        for end in range(len(word), 0, -1):
            if word[:end] in PIECES or end == 1:
                pieces.append(word[:end])
                word = word[end:]
                break
    return tuple(pieces)


text = "the cat sleeps the tokenizer sleeps the cat " * 1000
pieces = [piece for word in text.split() for piece in split_word(word)]

print(len(text.split()), "words")
print(split_word.cache_info())
print(split_word("tokenizer"))
