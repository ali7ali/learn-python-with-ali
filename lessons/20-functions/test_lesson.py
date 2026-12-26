"""Checks that the results shown in lesson 20 are real."""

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
    assert run("answers.py") == ["212.0 68.0", "0.75", "attention"]


def test_lesson():
    assert run("lesson.py") == [
        "------------",
        "Training",
        "------------",
        "Hello, Sara!",
        "Hello, Omar!",
        "0.75 75.0",
        "0.75",
        "None",
        "good bad",
        "0.75",
        "Help on function share_correct in module __main__:",
        "",
        "share_correct(answers)",
        "    Return the share of answers that are True, from 0 to 1.",
        "",
        "[('the', 3), ('sat', 2)]",
    ]


def test_network():
    assert run("network.py") == ["29", "-4"]


def test_missing_return():
    def double(x):
        x * 2

    assert double(4) is None
