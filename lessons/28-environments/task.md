# Lesson 28: tasks

These tasks are for the terminal. Work outside of the course folder, for example on your desktop. The answers are in `answers.md`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Make a project `my-first-project`, and add numpy. Read the `pyproject.toml`. | `uv init my-first-project`, `cd my-first-project`, `uv add numpy` | A line with `numpy>=...` under `dependencies` |
| 2. Delete the folder `.venv`. Then build it again. | It is a hidden folder. You can delete it in VS Code. Then `uv sync`. | `Creating virtual environment at: .venv`, and the packages |
| 3. Add pytest for the developers, and look at the tree. | `uv add --dev pytest`, `uv tree` | `pytest`, with four or five packages under it |

## Harder, optional

4. Copy `versions.py` into your project, and run it. Then change the version of numpy with `uv add "numpy<2.5"`. What changes in `uv.lock`?
5. Find a small AI project on GitHub. Which files with packages does it have? How would you start it?
