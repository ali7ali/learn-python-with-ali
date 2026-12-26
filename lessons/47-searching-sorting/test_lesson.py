"""Checks that the results shown in lesson 47 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == [
        "[('large', 0.93), ('medium', 0.85), ('small', 0.71)]",
        "3",
        "700",
    ]


def test_growth():
    assert run("growth.py") == [
        "1000: simple 499,500   merge 8,697",
        "2000: simple 1,999,000   merge 19,402",
        "4000: simple 7,998,000   merge 42,828",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "(5, 2)",
        "(None, 3)",
        "(999999, 20)",
        "[3, 8, 12, 17, 25, 40]",
        "[3, 8, 12, 17, 25, 40]",
        "1000 tests passed",
        "['banana', 'cherry', 'fig', 'kiwi']",
        "['fig', 'kiwi', 'banana', 'cherry']",
        "['banana', 'cherry', 'kiwi', 'fig']",
        "5 True",
        "2",
    ]


def test_next_token():
    assert run("next_token.py") == [
        "['mat', 'sofa', 'floor']",
        "[0.42, 0.63, 0.8]",
        "0.11 mat",
        "0.68 floor",
        "0.61 sofa",
        "0.20 mat",
        "0.40 mat",
    ]
