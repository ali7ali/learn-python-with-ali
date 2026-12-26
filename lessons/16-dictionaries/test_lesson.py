"""Checks that the results shown in lesson 16 are real."""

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
        *["1", "3"],
        *["False", "None", "-1"],
        "{'the': 10, 'cat': 1, 'dog': 3} 2",
        *["small 2", "large 8"],
        "0.001",
        "{'model': 'tiny', 'training': {'epochs': 5, 'lr': 0.001}}",
        "{'the': 0, 'cat': 1, 'sat': 2, 'on': 3, 'mat': 4}",
    ]


def test_tokens():
    assert run("tokens.py") == ["[1, 0, 3]", "the", "<unk>", "sat"]


def test_answers():
    assert run("answers.py") == [
        "unknown",
        "{'b': 1, 'a': 3, 'n': 2}",
        "adam 0.31",
        "{'epochs': 10, 'lr': 0.001, 'seed': 1}",
    ]


def test_mistakes_on_screen():
    vocab = {"the": 0, "cat": 1}
    with pytest.raises(KeyError, match="dog"):
        vocab["dog"]
    with pytest.raises(TypeError, match="unhashable type: 'list'"):
        vocab[[1, 2]] = 5
    with pytest.raises(RuntimeError, match="changed size during iteration"):
        for key in vocab:
            vocab.pop(key)
    vocab = {"the": 0, "cat": 1}
    for key in list(vocab):
        vocab.pop(key)
    assert vocab == {}
