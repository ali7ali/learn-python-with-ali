"""Checks that the results shown in lesson 40 are real."""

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
    assert run("answers.py") == ["None", "0.7", "[0, 1, 0, 2]", "2"]


def test_lesson():
    assert run("lesson.py") == [
        "2 5",
        "21 50",
        "21",
        "5 5",
        "100",
        "True False",
        "{'weight': 5, 'bias': 0}",
        "Model True",
        "True False",
    ]


def test_line_model():
    assert run("line_model.py") == ["{'weight': 0.0, 'bias': 0.0}", "2.00 1.00", "21.00"]


def test_shared():
    assert run("shared.py") == ["[0.9]", "[0.9] [] loss loss"]
