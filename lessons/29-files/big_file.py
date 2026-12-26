"""Read a large file, with very little memory. Run: uv run big_file.py"""

import tracemalloc
from pathlib import Path

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)
path = OUT / "big.txt"

with path.open("w", encoding="utf-8") as file:
    for number in range(500_000):
        file.write(f"line {number} of a long training text\n")

tracemalloc.start()
text = path.read_text(encoding="utf-8")
print(len(text.split()), "words, all at once")
print(tracemalloc.get_traced_memory()[1] // 1_000_000, "MB")
del text

tracemalloc.reset_peak()
words = 0
with path.open(encoding="utf-8") as file:
    for line in file:
        words += len(line.split())
print(words, "words, line by line")
print(tracemalloc.get_traced_memory()[1] / 1_000_000 < 1, "less than 1 MB")

path.unlink()
