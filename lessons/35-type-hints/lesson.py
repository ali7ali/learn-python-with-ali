"""Lesson 35: type hints. Run: uv run lesson.py"""

from collections.abc import Callable, Iterable


# Step 1 and 2: read and write type hints
def average(numbers: list[float]) -> float:
    """Return the average."""
    return sum(numbers) / len(numbers)


def count_words(texts: Iterable[str]) -> dict[str, int]:
    """Return how often every word appears."""
    counts: dict[str, int] = {}
    for text in texts:
        for word in text.split():
            counts[word] = counts.get(word, 0) + 1
    return counts


print(average([1.0, 2.0, 6.0]))
print(count_words(["the cat", "the dog"]))


# Step 3: maybe there is no value
def find_id(vocab: dict[str, int], word: str) -> int | None:
    """Return the number of a word, or None."""
    return vocab.get(word)


word_id = find_id({"the": 0, "cat": 1}, "dog")
if word_id is None:
    print("unknown word")
else:
    print(word_id + 1)


# In AI: a function as an argument
def apply(function: Callable[[float], float], numbers: list[float]) -> list[float]:
    """Call the function for every number."""
    return [function(number) for number in numbers]


print(apply(abs, [-1.5, 2.0]))
