"""Checks that the results shown in lesson 41 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == [
        "Model(weight=2, bias=1)",
        "Vector([3, 6]) Vector([3, 6])",
        "['hello', 'ai', 'world']",
    ]


def test_dataset():
    assert run("dataset.py") == [
        "3 ('so boring', 0)",
        "[('great film', 1), ('so boring', 0)]",
        "[('loved it', 1)]",
    ]


def test_lesson():
    lines = run("lesson.py")
    assert lines[0].startswith("<__main__.Plain object at")
    assert lines[1:] == [
        "Vector([1, 2, 3]) [Vector([1, 2, 3]), Vector([10, 20, 30])]",
        "Vector([11, 22, 33])",
        "TypeError: unsupported operand type(s) for +: 'Vector' and 'int'",
        "True False",
        "3 1 3 [2, 3]",
        "[2, 4, 6] True 6 3",
        "Vector([2, 4, 6])",
        "True",
    ]
