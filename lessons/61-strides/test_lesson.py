"""Checks that the results shown in lesson 61 are real."""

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
        "(48, 16, 4)",
        "72 9 9",
        "(1000000, 3) (0, 8)",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "[[0 1 2]",
        " [3 4 5]]",
        "8 48",
        "(24, 8)",
        "(8, 24)",
        "True",
        "(24, 16)",
        "[0 1 2 3 4 5] (24, 8)",
        "[0 3 1 4 2 5] (8, 16)",
        "True",
        "True False",
    ]


def test_tokens():
    assert run("tokens.py").splitlines() == [
        "100.0 MB on the disk",
        "(50000000,) 23456",
        "(4, 8)",
        "[31204 31205 31206 31207 31208 31209 31210 31211]",
        "True",
    ]


def test_columns_are_slower():
    lines = run("walk.py").splitlines()
    rows, columns = [float(line.split()[2]) for line in lines[:2]]
    assert columns > 3 * rows
