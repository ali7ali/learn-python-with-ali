"""Three type mistakes. Check them with: uv run mypy wrong.py"""


def average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def find_id(vocab: dict[str, int], word: str) -> int | None:
    return vocab.get(word)


average("0.9")
find_id({"cat": 1}, "dog") + 1
name: str = average([1.0, 2.0])
