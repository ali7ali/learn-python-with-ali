"""Checks that the results shown in lesson 68 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> str:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout


def test_answers():
    assert run("answers.py").splitlines() == [
        "5.0 5.0 5.0",
        "0.25 0.25 0.25",
        "True",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "15.0 15.0",
        "1.6666666666666667 1.6666666666666667",
        "0.05 0.05",
        "0.0 -1386.2943611198907",
        "[[19.0, 22.0], [43.0, 50.0]] [[19.0, 22.0], [43.0, 50.0]]",
        "[0.659 0.242 0.099] [0.659 0.242 0.099]",
        "1000 checks passed",
    ]


def test_loss():
    assert run("loss.py").splitlines() == [
        "0.6352",
        "0.6352",
        "[0.36 1.39 0.16]",
    ]


def test_stable():
    assert run("stable.py").splitlines() == [
        "[nan nan]",
        "[0.269 0.731]",
    ]
