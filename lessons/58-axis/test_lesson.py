"""Checks that the results shown in lesson 58 are real."""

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
        "2 0",
        "[[  8.33333333  15.         -18.33333333]",
        " [-11.66666667 -25.          11.66666667]",
        " [  3.33333333  10.           6.66666667]]",
        "[1. 2. 3.]",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "450 75.0 100",
        "[140 140 170]",
        "[240 210]",
        "[1 2]",
        "(2, 1)",
        "[[0.33 0.38 0.29]",
        " [0.29 0.24 0.48]]",
        "20.0 4.0",
        "0.82 4.08",
        "[[-1.22 -0.93]",
        " [ 0.   -0.46]",
        " [ 1.22  1.39]]",
        "[0. 0.] [1. 1.]",
    ]


def test_softmax():
    assert run("softmax.py").splitlines() == [
        "[[0.67 0.24 0.09]",
        " [0.33 0.33 0.33]] [1. 1.]",
        "[[0.88 0.73 0.5 ]",
        " [0.12 0.27 0.5 ]] [2.11 0.89]",
    ]
