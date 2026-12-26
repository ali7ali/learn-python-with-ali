"""Checks that the results shown in lesson 05 are real."""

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
        "9",
        "t o r",
        "token",
        "token izer izer",
        "True",
        "  Great! ",
        "Hello Sara, epoch 3 of 10",
        "loss: 0.123",
        "accuracy: 91.7%",
        "parameters: 7,000,000,000",
        "loss=0.123456",
        "Is this review positive or negative?",
        "Review: I love this phone",
        "Answer:",
    ]


def test_answers():
    assert run("answers.py") == [
        "tra mer",
        "dubai",
        "step 1,500 | loss 0.0457",
        "level",
        "Hello Sara",
    ]


def test_other_claims_on_screen():
    word = "tokenizer"
    with pytest.raises(TypeError, match="'str' object does not support item assignment"):
        word[0] = "T"
    with pytest.raises(IndexError, match="string index out of range"):
        word[9]
