"""Lesson 35: answers to the tasks. Try first. Check with: uv run mypy answers.py"""


# Task 1: add the types
def shorten(text: str, limit: int = 20) -> str:
    """Cut a text after some characters."""
    return text[:limit]


# Task 2: the word with the highest chance, or None
def best_word(chances: dict[str, float]) -> str | None:
    """Return the most likely word, or None for an empty dictionary."""
    if not chances:
        return None
    return max(chances, key=lambda word: chances[word])


# Task 3: use a value that could be None
def shout(word: str | None) -> str:
    """Return the word in large letters, or a question mark."""
    if word is None:
        return "?"
    return word.upper()


print(shorten("Attention is all you need", 9))
print(best_word({"mat": 0.6, "moon": 0.4}), best_word({}))
print(shout(best_word({"mat": 0.6})), shout(None))
