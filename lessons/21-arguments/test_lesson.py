"""Checks that the results shown in lesson 21 are real."""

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
        "What is a list? Answer in English, with at most 50 words.",
        "What is a list? Answer in English, with at most 20 words.",
        "6",
        "['cat'] ['dog']",
    ]


def test_experiments():
    assert run("experiments.py") == [
        "lr-0.1: 5 epochs, lr 0.1, batches of 64",
        "lr-0.01: 5 epochs, lr 0.01, batches of 64",
        "lr-0.001: 5 epochs, lr 0.001, batches of 64",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "10 epochs, lr 0.1, batches of 64",
        "10 epochs, lr 0.1, batches of 64",
        "10 epochs, lr 0.01, batches of 32",
        "10 epochs, lr 0.01, batches of 64",
        "[0.9]",
        "[0.9, 0.5]",
        "[0.9]",
        "[0.5]",
        "3.0",
        "6.0",
        "1 {'loss': 0.9, 'lr': 0.01}",
        "2 {'loss': 0.7, 'note': 'better'}",
        "5 epochs, lr 0.1, batches of 64",
        "3.0",
    ]


def test_errors_on_screen():
    def train(epochs, *, lr=0.01):
        return epochs, lr

    with pytest.raises(TypeError, match="takes 1 positional argument but 2 were given"):
        train(10, 0.1)
    with pytest.raises(TypeError, match="got an unexpected keyword argument 'learning_rate'"):
        train(10, learning_rate=0.1)
    with pytest.raises(SyntaxError, match="positional argument follows keyword argument"):
        compile("train(lr=0.1, 10)", "screen", "exec")
