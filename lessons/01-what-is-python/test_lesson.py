"""Checks that the results shown in lesson 01 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_hello():
    assert run("hello.py") == [
        "Hello, future AI engineer!",
        "Python is this many years old: 36",
    ]


def test_answers():
    assert run("answers.py") == ["Hello, Sara!", "86400", "I can fix this"]


def test_both_sums_are_equal():
    assert run("speed.py")[0] == "Same result: True"
