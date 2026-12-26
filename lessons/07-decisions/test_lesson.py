"""Checks that the results shown in lesson 07 are real."""

import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def run(name: str, typed: str = "") -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], input=typed, capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_lesson():
    assert run("lesson.py") == [
        "False",
        "True",
        "Not better",
        "ok",
        "Stop training",
        "Please enter a name",
        "False False True",
        "Testing starts",
    ]


@pytest.mark.parametrize(
    ("typed", "expected"),
    [
        ("0.29\n0\n", "Better: save the model and continue"),
        ("0.34\n1\n", "Not better, but try again"),
        ("0.34\n3\n", "Stop: no progress for a long time"),
    ],
)
def test_early_stop(typed, expected):
    assert run("early_stop.py", typed)[-1].endswith(expected)


def test_answers():
    assert run("answers.py") == ["odd", "excellent", "good batch size"]


def test_mistakes_on_screen():
    mode = "sleep"
    assert (mode == "train" or "test") == "test"
    with pytest.raises(SyntaxError, match="Maybe you meant '=='"):
        compile("if mode = 'train':\n    pass", "x", "exec")
    with pytest.raises(SyntaxError, match="expected ':'"):
        compile("if True\n    pass", "x", "exec")
    with pytest.raises(IndentationError, match="expected an indented block"):
        compile("if True:\npass", "x", "exec")
