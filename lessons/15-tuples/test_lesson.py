"""Checks that the results shown in lesson 15 are real."""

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


def test_lesson():
    assert run("lesson.py") == [
        "adam 3",
        "adam 0.31 12",
        "2 9",
        *["0.9 0.3", "[0.6, 0.5]"],
        *["sgd 0.42", "adam 0.31", "none 0.55", "(0.31, 'adam')"],
        "31 8",
    ]


def test_shape():
    assert run("shape.py") == [
        "(32, 3, 224, 224)",
        "<class 'tuple'>",
        "32 images, 224 x 224 pixels",
    ]


def test_answers():
    assert run("answers.py") == [
        "15.1.2027",
        *["<start>", "['I', 'like', 'cats']"],
        "8 20",
        "[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]",
    ]


def test_mistakes_on_screen():
    with pytest.raises(TypeError, match="'tuple' object does not support item assignment"):
        ("adam", 0.31)[1] = 0.2
    with pytest.raises(ValueError, match="too many values to unpack"):
        _a, _b = (1, 2, 3)
    assert type(5) is int
    assert type((5,)) is tuple
    low, high = 9, 2
    low = high
    high = low
    assert (low, high) == (2, 2)
    first, *rest = [1]
    assert (first, rest) == (1, [])
