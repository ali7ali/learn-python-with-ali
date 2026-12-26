"""Lesson 30: answers to the tasks. Try first. Run: uv run answers.py"""

import unicodedata


# Task 1: how many bytes per character?
def bytes_per_character(text):
    """Return the average number of UTF-8 bytes per character."""
    return len(text.encode("utf-8")) / len(text)


print(bytes_per_character("hello"), bytes_per_character("مرحبا"))


# Task 2: repair a broken text
def repair(text):
    """Repair UTF-8 that was read as cp1252."""
    return text.encode("cp1252").decode("utf-8")


print(repair("MÃ¼nchen"))


# Task 3: compare two texts in a fair way
def same(first, second):
    """Compare two texts, no matter how the accents are written."""
    return unicodedata.normalize("NFC", first) == unicodedata.normalize("NFC", second)


print(same("café", "cafe\u0301"))
