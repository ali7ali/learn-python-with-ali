"""Lesson 29: files and folders. Run: uv run lesson.py"""

from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

# Step 1: write a file. with closes it for us
with open(OUT / "notes.txt", "w", encoding="utf-8") as file:
    file.write("first line\n")
    file.write("second line\n")

# Step 2: read it
with open(OUT / "notes.txt", encoding="utf-8") as file:
    text = file.read()
print(repr(text))

# "a" adds to the end, and "w" starts again
with open(OUT / "notes.txt", "a", encoding="utf-8") as file:
    file.write("third line\n")

# Step 3: line by line
with open(OUT / "notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())

# Step 4: paths
path = HERE / "data" / "log.txt"
print(path.name, path.stem, path.suffix)
print(path.exists(), path.parent.name)

# Step 5: short forms, and searching
print(path.read_text(encoding="utf-8").splitlines()[0])
for found in sorted((HERE / "data").glob("*.txt")):
    print(found.name, found.stat().st_size)
