"""Checks that the results shown in lesson 30 are real."""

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
    assert run("answers.py") == ["1.0 2.0", "München", "True"]


def test_byte_tokens():
    assert run("byte_tokens.py") == [
        "[72, 105, 32, 240, 159, 164, 150]",
        "Hi 🤖",
        "hello 5 characters 5 tokens",
        "مرحبا 5 characters 10 tokens",
        "你好 2 characters 6 tokens",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "65 233 1605 129302",
        "A م",
        "A 1 [65]",
        "é 2 [195, 169]",
        "م 2 [217, 133]",
        "🤖 4 [240, 159, 164, 150]",
        "5 10",
        "b'caf\\xc3\\xa9' 5",
        "café",
        "cafÃ©",
        "café",
        "caf�",
        "False 1 2",
        "True",
        "3 11",
    ]


def test_broken():
    data = "café".encode("cp1252")
    assert data == b"caf\xe9"
    with pytest.raises(UnicodeDecodeError, match="can't decode byte 0xe9 in position 3"):
        data.decode("utf-8")
