"""Count words."""

from collections import Counter

from textkit.clean import clean


def top_words(text, count=3):
    """Return the most common words with their counts."""
    return Counter(clean(text).split()).most_common(count)
