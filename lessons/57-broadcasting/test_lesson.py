"""Checks that the results shown in lesson 57 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> str:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout


def test_answers():
    assert run("answers.py").splitlines() == [
        "(5, 4) (4,) (5, 4)",
        "(5, 4) (5,) no",
        "(5, 1) (1, 4) (5, 4)",
        "[[ 1  2  3  4  5]",
        " [ 2  4  6  8 10]",
        " [ 3  6  9 12 15]",
        " [ 4  8 12 16 20]",
        " [ 5 10 15 20 25]]",
        "[[ 9. 18. 27.]",
        " [20. 25. 30.]]",
    ]


def test_lesson():
    lines = [line.rstrip() for line in run("lesson.py").splitlines()]
    assert lines == [
        "[[11 21 31]",
        " [41 51 61]]",
        "(2, 3) (3,)",
        "[[11 22 33]",
        " [41 52 63]]",
        "(2, 3)",
        "(4, 2, 3)",
        "operands could not be broadcast together with shapes (2,3) (2,)",
        "(2, 1)",
        "[[110 120 130]",
        " [240 250 260]]",
        "[[  0  -3 -10]",
        " [  3   0  -7]",
        " [ 10   7   0]]",
        "[[ 0  3 10]",
        " [ 3  0  7]",
        " [10  7  0]]",
        "(3, 3)",
        "1.3333333333333333",
        "0.0",
    ]


def test_positions():
    assert run("positions.py").splitlines() == [
        "(32, 10, 64)",
        "(32, 10, 64)",
        "[[1 1 1 0 0]",
        " [1 0 0 0 0]",
        " [1 1 1 1 0]]",
    ]
