"""Lesson 44, step 6: a protocol says what an object can do. Check: uv run mypy byte_tokenizer.py"""

from typing import Protocol


class Tokenizer(Protocol):
    def encode(self, text: str) -> list[int]: ...


class ByteTokenizer:
    def encode(self, text: str) -> list[int]:
        return list(text.encode("utf-8"))


class WordCounter:
    def count(self, text: str) -> int:
        return len(text.split())


def length(tokenizer: Tokenizer, text: str) -> int:
    return len(tokenizer.encode(text))


if __name__ == "__main__":
    print(length(ByteTokenizer(), "café"))
