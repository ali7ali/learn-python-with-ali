"""Checks that the results shown in lesson 13 are real."""

import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_lesson():
    assert run("lesson.py") == [
        *["4", "0.9 0.35", "0.31"],
        *["[0.52, 0.31]", "[0.9, 0.52]"],
        "[0.95, 0.52, 0.31, 0.35]",
        *["[0.9, 0.5, 0.3]", "0.3 [0.9, 0.5]"],
        *["[70, 80, 95]", "[70, 95, 80]", "None", "[70, 80, 95]"],
        *["[9, 9, 9]", "9", "9", "27", "9"],
    ]


def test_puzzle():
    assert run("ranking.py") == ["None"]


def test_answers():
    assert run("answers.py") == [
        "[95, 88, 80]",
        "[0.9, 0.6, 0.6, 0.4, 0.4]",
        *["9.0", "7.0"],
        "9 [1, 1]",
    ]


def test_mistakes_on_screen():
    with pytest.raises(TypeError, match="does not support item assignment"):
        "cat"[0] = "b"
    image = [[0, 9, 0], [9, 9, 9]]
    with pytest.raises(TypeError):
        image[0, 1]
    history = [0.3]
    history.append([0.2, 0.1])
    assert history == [0.3, [0.2, 0.1]]
    numbers = [1, 2, 3, 4]
    for number in numbers:
        if number < 3:
            numbers.remove(number)
    assert numbers == [2, 3, 4]  # the 2 was skipped
