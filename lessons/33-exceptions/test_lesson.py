"""Checks that the results shown in lesson 33 are real."""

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
    assert run("answers.py") == [
        "3.0 None",
        "the learning rate must be between 0 and 1, not -1",
        "attempt 1: no answer",
        "attempt 2: no answer",
        "hello",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "0.5 None",
        "0.5",
        "no loss",
        "bad loss: could not convert string to float: 'n/a'",
        "([1, 2, 3, 4], [5])",
        "ValueError: share must be between 0 and 1, not 80",
        "got 7",
        "done",
        "not a number",
        "done",
    ]


def test_long_run():
    assert run("long_run.py") == [
        "train on: good example 1",
        "train on: another good one 0",
        "used: 2 bad: [(2, 'broken JSON'), (3, \"missing 'label'\")]",
    ]


def test_typing_mistake_is_hidden():
    assert run("hidden.py") == ["0"]
