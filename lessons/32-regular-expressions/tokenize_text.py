"""Cut a text into words and signs. Run: uv run tokenize_text.py"""

import re

PATTERN = re.compile(r" ?\w+| ?[^\w\s]+|\s+")


def split(text):
    """Cut a text into pieces. Nothing is lost."""
    return PATTERN.findall(text)


text = "Hello, world! It costs 25 dollars."
print(text.split())
print(split(text))
print("".join(split(text)) == text)
