"""Checks that every result shown in lesson 03 is real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, typed: str = "") -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], input=typed, capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_lesson_output():
    assert run("lesson.py") == [
        "<class 'int'>",
        "<class 'float'>",
        "<class 'str'>",
        "<class 'bool'>",
        "<class 'NoneType'>",
        "32",
        "7 5",
        "11",
        "4",
        "22",
        "3232",
        "64",
        "0.001",
        "32 images",
        "3",
        "True",
        "ValueError: invalid literal for int() with base 10: '3.9'",
        "tiny-model 0.001 32 True None",
    ]


def test_the_bug_and_the_fix():
    assert run("double.py", "32\n") == ["Batch size: Doubled: 3232"]
    assert run("double_fixed.py", "32\n") == ["Batch size: Doubled: 64"]


def test_answers():
    assert run("answers.py") == ["<class 'str'>", "10", "100", "0", "2 1"]
