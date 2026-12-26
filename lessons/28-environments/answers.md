# Lesson 28: answers

## Task 1

```
uv init my-first-project
cd my-first-project
uv add numpy
```

In `pyproject.toml`, you find:

```toml
dependencies = [
    "numpy>=2.5.5",
]
```

Your version can be newer. That is fine.

## Task 2

Delete the folder `.venv`. On macOS and Linux, `rm -r .venv` does it. In PowerShell, use `Remove-Item -Recurse .venv`. Look twice at the name before you press Enter.

```
uv sync
```

uv makes a new environment. It is fast, because uv keeps the downloaded packages in a cache.

## Task 3

```
uv add --dev pytest
uv tree
```

You asked for numpy and pytest. These came with pytest: `iniconfig`, `packaging`, `pluggy` and `pygments`. On Windows, there is also `colorama`.
