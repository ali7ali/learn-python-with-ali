"""Clean text, and cut it into paragraphs."""

import re
import unicodedata

TAG = re.compile(r"<[^>]+>")
WORD = re.compile(r"\w+")
EMAIL = re.compile(r"\S+@\S+\.\w+")


def clean(text: str) -> str:
    """Remove tags, hide email addresses, and repair the spaces."""
    text = unicodedata.normalize("NFC", text)
    text = TAG.sub("", text)
    text = EMAIL.sub("<EMAIL>", text)
    return " ".join(text.split())


def paragraphs(text: str, min_words: int = 5) -> list[str]:
    """Return the clean paragraphs that are long enough."""
    parts = [clean(part) for part in re.split(r"\n\s*\n", text)]
    return [part for part in parts if len(WORD.findall(part)) >= min_words]
