"""Checks that the results shown in lesson 44 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == [
        "Book(title='Python', pages=100) True",
        '{"lr": 0.01, "optimizer": "adam"}',
        "True",
        "woof beep",
    ]


def test_byte_tokenizer():
    assert run("byte_tokenizer.py") == ["5"]


def test_experiments():
    assert run("experiments.py") == [
        "64",
        '{"layers": 2, "heads": 12, "width": 768, "vocab_size": 50257, "dropout": 0.0}',
        '{"layers": 2, "heads": 12, "width": 768, "vocab_size": 50257, "dropout": 0.1}',
        '{"layers": 2, "heads": 12, "width": 768, "vocab_size": 50257, "dropout": 0.2}',
        "True",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "Point(x=1, y=2) True",
        "Run(name='first', epochs=10, losses=[0.9])",
        "Run(name='second', epochs=3, losses=[])",
        "ValueError: mutable default <class 'list'> for field losses is not allowed: use default_factory",
        "FrozenInstanceError: cannot assign to field 'lr'",
        "Config(layers=2, width=128, heads=4, lr=0.1)",
        "Config(layers='two', width=128, heads=4, lr=0.001)",
        "ValueError: width 100 can't be split into 3 heads",
        "{'layers': 2, 'width': 128, 'heads': 4, 'lr': 0.001}",
        "True TEST ['train', 'valid', 'test']",
        "ValueError: 'trian' is not a valid Split",
    ]


def test_mypy_finds_the_mistake():
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "wrong.py"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert 'has incompatible type "WordCounter"; expected "Tokenizer"' in result.stdout
