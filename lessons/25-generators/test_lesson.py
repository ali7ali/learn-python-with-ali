"""Checks that the results shown in lesson 25 are real."""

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
    assert run("answers.py") == [
        "[1, 4, 9, 16]",
        "['cat', 'dog', 'bird', 'cat', 'dog', 'bird', 'cat']",
        "[['the', 'cat'], ['cat', 'sat'], ['sat', 'down']]",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "the",
        "cat",
        "the",
        "cat",
        "[3, 2, 1]",
        "ready",
        "load 1",
        "1",
        "load 2",
        "2",
        "6 0",
        "['the', 'cat', 'sat', 'the', 'end']",
        "[0, 2, 4, 6, 8]",
        "[(1, 2), (3, 4), (5,)]",
    ]


def test_stream():
    assert run("stream.py") == [
        "read: the cat sat",
        "read: on the mat",
        "['the', 'cat', 'sat', 'on']",
        "read: the end",
        "['the', 'mat', 'the', 'end']",
    ]


def test_memory():
    first, second, third = run("memory.py")
    assert int(first.split()[1]) > 8_000_000
    assert int(second.split()[1]) < 300
    assert third == "True"


def test_generator_has_no_length():
    numbers = (n for n in range(3))
    with pytest.raises(TypeError, match="object of type 'generator' has no len"):
        len(numbers)
    with pytest.raises(StopIteration):
        next(iter([]))
