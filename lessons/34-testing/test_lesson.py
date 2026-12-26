"""Checks that the results shown in lesson 34 are real."""

import math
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


def test_floats():
    assert run("floats.py") == ["False", "0.30000000000000004", "True"]


def test_shapes():
    assert run("shapes.py") == ["(2, 2) [[4, 5], [10, 11]]"]


def fails(folder: str) -> str:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=HERE / folder,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


def test_example():
    assert "7 passed" in fails("example")


def test_answers():
    subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", HERE / "answers.py"], check=True
    )


def test_simple_softmax_fails_with_large_scores():
    with pytest.raises(OverflowError, match="math range error"):
        math.exp(1000)
