"""Checks that the results shown in lesson 08 are real."""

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
        *["c", "a", "t"],
        *["Round 0", "Round 1", "Round 2"],
        *["2", "5", "8"],
        "Sum: 5050",
        *["0 c", "1 a", "2 t"],
        "Accuracy: 0.8",
    ]


def test_epochs():
    batches = ["  images 0 to 39", "  images 40 to 79", "  images 80 to 99"]
    assert run("epochs.py") == ["Epoch 1", *batches, "Epoch 2", *batches]


def test_answers():
    assert run("answers.py") == [
        *["5", "4", "3", "2", "1", "Start!"],
        "Letter e: 5",
        "Wrong at position 2",
        "Even numbers: 2550",
    ]


def test_mistakes_on_screen():
    total = 0
    for number in range(1, 4):
        total = 0
        total += number
    assert total == 3
    assert list(zip("abc", "xy")) == [("a", "x"), ("b", "y")]
