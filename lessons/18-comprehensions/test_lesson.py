"""Checks that the results shown in lesson 18 are real."""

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
        "['cat', 'dog', 'bird']",
        "[0.4, 0.2]",
        "['bad', 'good', 'bad', 'good']",
        *["{'cat': 3, 'dog': 3, 'bird': 4}", "{3, 4}"],
        *["[[1, 0, 0], [0, 0, 0]]", "[1, 0, 0, 0, 0, 0]"],
        "2",
    ]


def test_tokenizer():
    assert run("tokenizer.py") == ["[3, 2, 4, 4, 5]", "hello"]


def test_answers():
    assert run("answers.py") == [
        "[1, 4, 9, 16, 25]",
        "['train.py', 'model.py']",
        "{0: 'the', 1: 'cat', 2: 'sat'}",
        "[0.2, 0.3, 0.5]",
    ]


def test_mistakes_on_screen():
    for code in ("[x for x in a if x > 0 else 0]", "good = x for x in a"):
        with pytest.raises(SyntaxError):
            compile(code, "screen", "exec")
    compile("[a * b for a in x if a > 0 for b in y if b != a if a + b < 9]", "screen", "exec")
    assert [print(x) for x in [1, 2]] == [None, None]
