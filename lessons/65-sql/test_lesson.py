"""Checks that the results shown in lesson 65 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> str:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout


def test_answers():
    assert run("answers.py").splitlines() == [
        "[(3,), (6,)]",
        "[('water',)]",
        "9",
    ]


def test_chats():
    assert run("chats.py").splitlines() == [
        "('v1', 4, 180.0, 0.5)",
        "('v2', 4, 110.0, 0.75)",
    ]


def test_injection():
    assert run("injection.py").splitlines() == [
        "8 orders",
        "0 orders",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "('tea', 2)",
        "('coffee', 1)",
        "('coffee', 3)",
        "(5, 'Cairo', 4)",
        "(3, 'Dubai', 3)",
        "(1, 'Dubai', 2)",
        "(6, 'Dubai', 2)",
        "(7, 'Dubai', 2)",
        "('Cairo', 2, 5)",
        "('Dubai', 4, 9)",
        "('Dubai', 29.5)",
        "('Cairo', 11.5)",
        "('Berlin', 7.5)",
        "(2, 'coffee')",
        "(5, 'tea')",
        "UNIQUE constraint failed: orders.id",
        "(9,)",
        "(2.0,)",
        "    drink  cups",
        "0  coffee     7",
        "1   juice     3",
        "2     tea     7",
    ]
