"""Checks that the results shown in lesson 56 are real."""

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
        "[ 4  9 14 19]",
        "[[ 0  1  2  3  4]",
        " [10 11 12 13 14]]",
        "[[ 6  7  8]",
        " [11 12 13]]",
        "[3 0 4 0] [ 3 -1  4 -5]",
    ]


def test_batches():
    assert run("batches.py").splitlines() == [
        "[4 0] (2, 2, 2) [4 0]",
        "[5 2] (2, 2, 2) [5 2]",
        "[1 3] (2, 2, 2) [1 3]",
        "(6, 4)",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "[[ 0  1  2  3]",
        " [ 4  5  6  7]",
        " [ 8  9 10 11]]",
        "6",
        "[4 5 6 7]",
        "[1 5 9]",
        "[[4 5]",
        " [8 9]]",
        "[False  True  True False  True]",
        "[38 25 30]",
        "[21 38 25  0 30]",
        "[21 25]",
        "[[ 8  9 10 11]",
        " [ 0  1  2  3]]",
        "[[ 3  0]",
        " [ 7  4]",
        " [11  8]]",
        "[99  1  2  3  4  5]",
        "True",
        "[99  1  2  3  4  5]",
        "False",
        "[99  1  2  3  4  5]",
        "[[0 1 2]",
        " [3 4 5]]",
        "[[0 1]",
        " [2 3]",
        " [4 5]]",
        "[ 0  1  2  3  4  5  6  7  8  9 10 11]",
        "[[ 0  4  8]",
        " [ 1  5  9]",
        " [ 2  6 10]",
        " [ 3  7 11]]",
        "(4, 3)",
    ]
