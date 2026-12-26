"""What is inside a notebook file? Run: uv run look_inside.py"""

import json
from pathlib import Path

HERE = Path(__file__).parent

notebook = json.loads((HERE / "broken.ipynb").read_text(encoding="utf-8"))
print(list(notebook))

for cell in notebook["cells"]:
    print(cell["cell_type"], cell["execution_count"], cell["source"])
