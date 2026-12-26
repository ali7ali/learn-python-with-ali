"""Lesson 72: answers to the tasks. Try first. Task 1 needs the wheel: run "uv build" before."""

import zipfile
from pathlib import Path


# Task 1: what is in the wheel?
def names_in(wheel: Path) -> list[str]:
    with zipfile.ZipFile(wheel) as file:
        return file.namelist()


# Task 2: the next version number
def bump(version: str, change: str) -> str:
    major, minor, patch = map(int, version.split("."))
    match change:
        case "break":
            return f"{major + 1}.0.0"
        case "new":
            return f"{major}.{minor + 1}.0"
        case "repair":
            return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"unknown change: {change!r}")


# Task 3: in pyproject.toml of your project
#
#     [project.scripts]
#     my-command = "my_package.cli:main"
#
# Then: uv sync, and uv run my-command

if __name__ == "__main__":
    print(bump("0.1.0", "new"), bump("1.4.2", "repair"), bump("1.4.2", "break"))
    for wheel in sorted((Path(__file__).parent / "dist").glob("*.whl")):
        print(*names_in(wheel), sep="\n")
