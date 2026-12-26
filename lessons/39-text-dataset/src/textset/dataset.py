"""Remove duplicates, and split the data."""

import hashlib


def unique(texts: list[str]) -> list[str]:
    """Keep the first one of each text. Large and small letters count as the same."""
    seen: set[str] = set()
    result = []
    for text in texts:
        key = text.lower()
        if key not in seen:
            seen.add(key)
            result.append(text)
    return result


def is_test(text: str, percent: int) -> bool:
    """Decide by the text itself, so the same text always goes to the same side."""
    data = text.lower().encode("utf-8")
    number = int(hashlib.sha256(data).hexdigest(), 16)
    return number % 100 < percent


def split(texts: list[str], percent: int) -> tuple[list[str], list[str]]:
    """Return the training texts and the test texts."""
    train = [text for text in texts if not is_test(text, percent)]
    test = [text for text in texts if is_test(text, percent)]
    return train, test
