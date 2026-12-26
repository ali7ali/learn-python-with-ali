"""Checks that the results shown in lesson 22 are real."""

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


def test_answers():
    assert run("answers.py") == ["Hello, Sara! Salam, Omar!", "101 102", "4.0 6.0 6.0"]


def test_lesson():
    assert run("lesson.py") == [
        "16",
        "0.1",
        "inside: 0.5",
        "outside: 0.1",
        "2",
        "20 30",
        "1 2 3",
        "1",
    ]


def test_schedule():
    assert run("schedule.py") == ["[0.25, 0.5, 0.75, 1.0, 1.0, 1.0]"]


def test_problem():
    result = subprocess.run(
        [sys.executable, HERE / "problem.py"], capture_output=True, text=True, check=False
    )
    assert result.stderr.splitlines()[-1] == (
        "UnboundLocalError: cannot access local variable 'step' "
        "where it is not associated with a value"
    )


def test_errors_on_screen():
    with pytest.raises(NameError, match="name 'result' is not defined"):
        eval("result")
    with pytest.raises(TypeError, match="'int' object is not callable"):
        eval("sum([1, 2])", {"sum": 5})
