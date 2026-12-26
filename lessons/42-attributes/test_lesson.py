"""Checks that the results shown in lesson 42 are real."""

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
        "0.9",
        "dropout must be at least 0 and below 1, not 50",
        "0.1",
        "locked: lr can't change",
        "0.1",
    ]


def test_endless():
    assert run("endless.py") == ["RecursionError: maximum recursion depth exceeded"]


def test_lesson():
    assert run("lesson.py") == [
        "12",
        "40",
        "AttributeError: property 'size' of 'Layer' object has no setter",
        "0.01",
        "ValueError: lr must be positive, not -5",
        "image text text",
        "{'kind': 'image'} {}",
        "text",
        "2 {'layers': 2, 'lr': 0.1}",
        "AttributeError: no setting with the name leyers",
        "set loss to 0.9",
        "set loss to 0.5",
        "0.5",
    ]


def test_mini_module():
    assert run("mini_module.py") == ["['weight', 'bias']"]
