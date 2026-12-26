"""Checks that the results shown in lesson 59 are real."""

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
        "0.167 0.167",
        "8 2 []",
        "3.14",
    ]


def test_birthday():
    assert run("birthday.py").splitlines() == [
        "10 0.12",
        "23 0.51",
        "40 0.89",
        "60 0.99",
    ]


def test_how_sure():
    assert run("how_sure.py").splitlines() == [
        "      100 0.4000 0.6800",
        "   10,000 0.4901 0.5102",
        "1,000,000 0.4992 0.5005",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "[1 5 4 3 3]",
        "[1 5 4 3 3]",
        "[6 1 5 2 1]",
        "[0.64 0.27 0.04]",
        "['tea' 'tea' 'tea' 'juice']",
        "['juice' 'coffee' 'coffee' 'coffee']",
        "[2 3 0 1]",
        "['car' 'bus' 'cat' 'dog']",
        "['thing' 'thing' 'animal' 'animal']",
        "170.0 10.0",
        "0.68",
    ]


def test_next_word():
    assert run("next_word.py").splitlines() == [
        "0.2 [0.99 0.01 0.  ] ['mat' 'mat' 'mat' 'mat' 'mat' 'mat']",
        "1.0 [0.71 0.26 0.04] ['sofa' 'mat' 'mat' 'mat' 'sofa' 'mat']",
        "3.0 [0.48 0.34 0.18] ['mat' 'sofa' 'mat' 'mat' 'mat' 'mat']",
    ]
