"""Checks that the results shown in lesson 43 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == ["Rex says ... woof 3", "ReLU 0 0", "Sigmoid 0.12 0.5", "0.4"]


def test_forgot():
    assert run("forgot.py") == ["AttributeError: 'LineModel' object has no attribute 'name'"]


def test_lesson():
    assert run("lesson.py") == [
        "I am same",
        "I am line",
        "same 2",
        "line 6",
        "5",
        "TypeError: Can't instantiate abstract class Unfinished without an implementation for abstract method 'encode'",
        "['LineModel', 'Model', 'object']",
        "True False",
        "training line",
    ]


def test_network():
    assert run("network.py") == ["41 1"]
