"""Lesson 54: answers to the tasks. Try first."""

import json
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

# Task 1: a notebook with your own numbers. This is the code of its cells.
steps = [4000, 8500, 6100]
print(max(steps), sum(steps) / len(steps))

# Task 2: repair broken.ipynb. The last cell must be in the middle.
notebook = json.loads((HERE / "broken.ipynb").read_text(encoding="utf-8"))
first, second, third = notebook["cells"]
notebook["cells"] = [first, third, second]
path = OUT / "repaired.ipynb"
path.write_text(json.dumps(notebook, indent=1), encoding="utf-8")
print(["".join(cell["source"]) for cell in notebook["cells"]])


# Task 3: take only the code out of a notebook
def only_code(path: Path) -> str:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    code = ["".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code"]
    return "\n".join(code)


print(only_code(HERE / "first.ipynb"))
