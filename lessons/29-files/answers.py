"""Lesson 29: answers to the tasks. Try first. Run: uv run answers.py"""

from pathlib import Path

HERE = Path(__file__).parent


# Task 1: count lines, words and characters
def count_file(path):
    """Return the number of lines, words and characters, line by line."""
    lines = words = characters = 0
    with path.open(encoding="utf-8") as file:
        for line in file:
            lines += 1
            words += len(line.split())
            characters += len(line)
    return lines, words, characters


# Task 2: the best loss from a log file
def best_loss(path):
    """Return the smallest loss of a log file."""
    with path.open(encoding="utf-8") as file:
        return min(float(line.split()[-1]) for line in file)


# Task 3: the largest files in a folder
def largest(folder, count=3):
    """Return the names of the largest files, also from the folders inside."""
    files = [path for path in folder.rglob("*") if path.is_file()]
    files.sort(key=lambda path: path.stat().st_size, reverse=True)
    return [path.name for path in files[:count]]


if __name__ == "__main__":
    print(count_file(HERE / "data" / "story.txt"))
    print(best_loss(HERE / "data" / "log.txt"))
    print(largest(HERE / "data"))
