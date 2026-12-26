"""Checks that the results shown in lesson 46 are real."""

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
    assert run("answers.py") == ["a: O(n), b: O(n²), c: O(1), d: O(log n)", "True False", "['cat']"]


def test_attention():
    assert [line.split() for line in run("attention.py")] == [
        ["9"],
        ["1,000", "tokens:", "1,000,000", "pairs"],
        ["2,000", "tokens:", "4,000,000", "pairs"],
        ["100,000", "tokens:", "10,000,000,000", "pairs"],
    ]


def test_lesson():
    lines = run("lesson.py")
    assert lines[:6] == [
        "1000 1000",
        "2000 2000",
        "4000 4000",
        "1000 1000000",
        "2000 4000000",
        "4000 16000000",
    ]
    assert lines[6:9] == ["1000 10", "1000000 20", "1000000000 30"]
    assert lines[-1].endswith("28 hours")


def test_the_set_is_faster():
    seconds = [float(line.split(", ")[1].split()[0]) for line in run("duplicates.py")]
    assert seconds[1] < seconds[0] / 50
    assert seconds[2] > 2.5 * seconds[0]  # twice the data, about four times the work
