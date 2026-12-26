"""Were the cells of a notebook run from top to bottom?

Run: uv run check_order.py first.ipynb broken.ipynb
"""

import json
import sys
from pathlib import Path


def check(path: Path) -> str:
    """Compare the numbers of the code cells with 1, 2, 3 and so on."""
    notebook = json.loads(path.read_text(encoding="utf-8"))
    code_cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
    numbers = [cell["execution_count"] for cell in code_cells]
    if numbers == [None] * len(numbers):
        return "not run yet"
    if numbers == list(range(1, len(numbers) + 1)):
        return "in order"
    return f"NOT in order: {numbers}"


if __name__ == "__main__":
    for name in sys.argv[1:]:
        print(name, check(Path(name)))
