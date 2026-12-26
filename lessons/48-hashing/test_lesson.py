"""Checks that the results shown in lesson 48 are real."""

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
        "[['cat', 'act'], ['dog', 'god'], ['bird']]",
        "5 20365011074",
        "[3, 3]",
    ]


def test_kv_idea():
    assert run("kv_idea.py") == ["10 55 10", "100 5050 100", "1000 500500 1000"]


def test_lesson():
    lines = run("lesson.py")
    assert lines[:7] == [
        "cat 0",
        "dog 2",
        "bird 1",
        "act 0",
        "[[('cat', 0), ('act', 3)], [('bird', 2)], [('dog', 1)], [], [], [], [], []]",
        "3",
        "door",
    ]
    assert lines[7].startswith("TypeError:")
    assert "unhashable type: 'list'" in lines[7]
    assert lines[8:] == [
        "calculate 4",
        "calculate 5",
        "16 16 25 16",
        "CacheInfo(hits=2, misses=2, maxsize=1000, currsize=2)",
        "3",
        "[0, 1, 2, 1, 1, 2, 2]",
    ]


def test_new_every_time():
    first, second = run("new_every_time.py"), run("new_every_time.py")
    assert first[0] == second[0] == "True"
    assert first[1] != second[1]


def test_word_cache():
    assert run("word_cache.py") == [
        "8000 words",
        "CacheInfo(hits=7996, misses=4, maxsize=10000, currsize=4)",
        "('token', 'izer')",
    ]
