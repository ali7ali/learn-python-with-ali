"""Checks that the results shown in lesson 04 are real."""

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
        "9 5 14 49",
        "31.25",
        "31",
        "8",
        "14",
        "20",
        "-9 9",
        "0.30000000000000004",
        "0.75",
        "False",
        "True",
        "0.30000000000000004",
        "2 4",
        "1267650600228229401496703205376",
    ]


def test_small_floats():
    assert run("small_floats.py") == [
        "64 bits: 0.1",
        "32 bits: 0.10000000149011612",
        "16 bits: 0.0999755859375",
        "2048 + 1 with 16 bits: 2048.0",
    ]


def test_answers():
    assert run("answers.py") == [
        "Full batches: 781",
        "Images left: 16",
        "90.0",
        "False",
        "True",
        "-4",
        "True",
    ]


def test_other_claims_on_screen():
    assert -(3**2) == eval("-3 ** 2") == -9
    assert 16 / 4 == 4.0 and isinstance(16 / 4, float)
    total = 0.0
    for _ in range(10):
        total += 0.1
    assert str(total) == "0.9999999999999999"
