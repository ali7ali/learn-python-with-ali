"""Checks that the results shown in lesson 17 are real."""

import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from timeit import timeit

import pytest

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_lesson():
    assert run("lesson.py") == [
        *["5 2", "['cat', 'dog']"],
        *["{'c.png'}", "{'d.png'}", "4"],
        *["Counter({'cat': 3, 'dog': 2})", "3 0", "[('cat', 3)]"],
        "['a.png', 'c.png']",
        "{'cat': ['a.png', 'c.png'], 'dog': ['b.png']}",
    ]


def test_leak():
    assert run("leak.py") == ["2 of 2 test questions were in the training data"]


def test_answers():
    assert run("answers.py") == [
        "5",
        "[('the', 3), ('and', 2)]",
        "{3: ['cat', 'dog'], 4: ['bird', 'fish']}",
        "['the', 'cat', 'and', 'dog', 'bird']",
    ]


def test_set_is_much_faster():
    numbers = list(range(1_000_000))
    fast = set(numbers)
    slow_time = timeit(lambda: -1 in numbers, number=3) / 3
    fast_time = timeit(lambda: -1 in fast, number=10_000) / 10_000
    assert slow_time > 1000 * fast_time


def test_mistakes_on_screen():
    assert type({}) is dict
    unique = {1, 2}
    with pytest.raises(TypeError, match="not subscriptable"):
        unique[0]
    with pytest.raises(AttributeError):
        {1}.append(5)
    groups = defaultdict(list)
    assert "bird" not in groups
    assert not groups["bird"]
    assert "bird" in groups  # just looking has made the key
