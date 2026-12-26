"""Checks that the results shown in lesson 24 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == ["120", "0 1 3", "['model.py', 'load.py', 'README.md']"]


def test_graph():
    assert run("graph.py") == ["14"]


def test_lesson():
    assert run("lesson.py") == [
        "3",
        "2",
        "1",
        "Go!",
        "9",
        "[1, 2, 3, 4, 5, 6]",
        "220 120",
        "model: 220",
        "    embedding: 50",
        "    block: 120",
        "        attention: 40",
        "        mlp: 80",
        "    head: 50",
    ]


def test_forever():
    result = subprocess.run(
        [sys.executable, HERE / "forever.py"], capture_output=True, text=True, check=False
    )
    assert result.stderr.splitlines()[-1].startswith(
        "RecursionError: maximum recursion depth exceeded"
    )
    assert sys.getrecursionlimit() >= 1000
