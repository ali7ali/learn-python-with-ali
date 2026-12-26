"""Checks that the results shown in lesson 11 are real."""

import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_lesson():
    assert run("lesson.py") == [
        "Guess and check: 1.4143 after 14,143 steps",
        "Bisection: 1.4142 after 15 steps",
        "  guess 1 is 1.5",
        "  guess 2 is 1.4166666666666665",
        "  guess 3 is 1.4142156862745097",
        "Newton: 1.4142 after 3 steps",
    ]
    assert f"{math.sqrt(2):.4f}" == "1.4142"


def test_answers():
    assert run("answers.py") == [
        "Root of 10: 3.162",
        "Rounds: 20",
        "Newton: 1.4142 after 9 steps",
        "Cube root of 27: 3.000",
    ]


def test_first_steps_of_bisection_on_screen():
    low, high, middles = 0.0, 2.0, []
    for _ in range(4):
        middle = (low + high) / 2
        middles.append(middle)
        if middle * middle < 2:
            low = middle
        else:
            high = middle
    assert middles == [1.0, 1.5, 1.25, 1.375]
