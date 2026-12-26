"""Checks that the results shown in lesson 35 are real."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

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
    assert run("answers.py") == ["Attention", "mat None", "MAT ?"]


def test_lesson():
    assert run("lesson.py") == [
        "3.0",
        "{'the': 2, 'cat': 1, 'dog': 1}",
        "unknown word",
        "[1.5, 2.0]",
    ]


def mypy(name: str) -> str:
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--cache-dir", os.devnull, HERE / name],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


def test_mypy():
    pytest.importorskip("mypy")
    assert "Success: no issues found" in mypy("lesson.py")
    assert "Success: no issues found" in mypy("answers.py")
    output = mypy("wrong.py")
    assert 'has incompatible type "str"; expected "list[float]"' in output
    assert 'Unsupported operand types for + ("None" and "int")' in output
    assert "Found 3 errors in 1 file" in output


def test_python_ignores_type_hints():
    def double(x: int) -> int:
        return x * 2

    assert double("ab") == "abab"  # type: ignore[arg-type]
