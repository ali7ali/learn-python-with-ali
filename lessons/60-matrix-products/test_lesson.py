"""Checks that the results shown in lesson 60 are real."""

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
        "(2, 3) (3, 5) (2, 5)",
        "(2, 3) (2, 3) no",
        "(8, 2, 3) (3, 4) (8, 2, 4)",
        "[[1. 1. 0.]",
        " [1. 1. 0.]",
        " [0. 0. 1.]]",
        "[[1. 1. 0.]",
        " [1. 1. 0.]",
        " [0. 0. 1.]]",
    ]


def test_attention():
    assert run("attention.py").splitlines() == [
        "(32, 10, 10) (32, 10, 64)",
        "1.0",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "[[11 12]",
        " [25 20]]",
        "11",
        "(2, 3) (3, 2) (2, 2)",
        "matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 2 is different from 3)",
        "[[10  0]",
        " [ 0 40]]",
        "[[10 20]",
        " [30 40]]",
        "(32, 10, 16)",
        "(32, 10, 10)",
        "[[11 12]",
        " [25 20]]",
        "[3 4]",
        "(32, 10, 10)",
        "(8, 3, 28, 28)",
        "(8, 2352)",
    ]
