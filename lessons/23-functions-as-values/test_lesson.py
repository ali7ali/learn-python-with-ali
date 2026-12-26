"""Checks that the results shown in lesson 23 are real."""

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
    assert run("answers.py") == ["['is', 'all', 'you', 'need', 'attention']", "mat", "hello world"]


def test_lesson():
    assert run("lesson.py") == [
        "0 5",
        "25",
        "[0, 0, 3]",
        "[4, 0, 9]",
        "[-1, 1, 4]",
        "[('large', 0.19), ('medium', 0.27), ('small', 0.42)]",
        "('large', 0.19)",
        "dog",
        "['cat', 'dog', 'bird']",
        "['cat', 'dog', 'bird']",
        "['DOG']",
        "3.14 2.72",
    ]


def test_losses():
    assert run("losses.py") == ["absolute 1.0 0.75", "squared 1.0 2.25"]


def test_loop_trap():
    functions = [lambda x: x * n for n in [1, 2, 3]]  # noqa: B023
    assert [function(10) for function in functions] == [30, 30, 30]
    fixed = [lambda x, n=n: x * n for n in [1, 2, 3]]
    assert [function(10) for function in fixed] == [10, 20, 30]
