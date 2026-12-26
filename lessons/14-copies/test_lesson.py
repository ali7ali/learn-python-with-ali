"""Checks that the results shown in lesson 14 are real."""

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
        "[9.9, 0.2]",
        *["True False", "True True"],
        "[0.5, 0.2]",
        "[[99, 2], [3, 4]]",
        "[[1, 2], [3, 4]]",
        "6 5",
    ]


def test_best_model():
    assert run("best_model.py") == ["Best loss: 0.3", "Best weights: [3.0]"]
    assert run("best_model_fixed.py") == ["Best loss: 0.3", "Best weights: [2.0]"]


def test_views():
    assert run("views.py") == ["[1, 2, 3, 4]", "[99  2  3  4]"]


def test_answers():
    assert run("answers.py") == [
        "[1, 2, 3] [1, 2, 3, 4]",
        "[[1, 0, 0], [0, 0, 0]]",
        "[[64, 32], [10]]",
        *["[1, 2] True", "1 False"],
    ]


def test_same_row_two_times():
    grid = [[0, 0, 0]] * 2
    grid[0][0] = 1
    assert grid == [[1, 0, 0], [1, 0, 0]]
