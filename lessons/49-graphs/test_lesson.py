"""Checks that the results shown in lesson 49 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == ["Hello world", "['transformer', 'attention']", "5"]


def test_backward_order():
    assert run("backward_order.py") == [
        "forward:  w x product b prediction y error loss",
        "backward: loss error y prediction b product x w",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "True False",
        "Sara deque(['Omar', 'Lina'])",
        "(1, 'fix the bug')",
        "[0.42, 0.21]",
        "{'Sara': 0, 'Omar': 1, 'Lina': 1, 'Adam': 2, 'Noor': 3}",
        "['Sara', 'Omar', 'Adam', 'Lina', 'Noor']",
        "['download', 'clean', 'config', 'train', 'test']",
    ]


def test_library():
    order, error = run("library.py")
    assert order.index("download") < order.index("clean") < order.index("train")
    assert order.index("train") < order.index("test")
    assert error.startswith("CycleError:")
