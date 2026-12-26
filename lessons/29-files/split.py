"""Split a text into training and test lines. Run: uv run split.py"""

from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

lines = (HERE / "data" / "story.txt").read_text(encoding="utf-8").splitlines()
border = int(len(lines) * 0.8)

(OUT / "train.txt").write_text("\n".join(lines[:border]) + "\n", encoding="utf-8")
(OUT / "test.txt").write_text("\n".join(lines[border:]) + "\n", encoding="utf-8")

for name in ["train.txt", "test.txt"]:
    with (OUT / name).open(encoding="utf-8") as file:
        print(name, sum(1 for _ in file), "lines")
