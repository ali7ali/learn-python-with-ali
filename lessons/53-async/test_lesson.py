"""Checks that the results shown in lesson 53 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )


def seconds(line: str) -> float:
    return float(line.split(" s")[0].split()[-1])


def test_answers():
    assert run("answers.py").stdout.splitlines() == [
        "toast is ready",
        "tea is ready",
        "here I am",
        "[0, 1, 2, 3, 4, 5] True",
    ]


def test_forgot():
    result = run("forgot.py")
    assert result.stdout == "<class 'coroutine'>\n"
    assert "was never awaited" in result.stderr


def test_lesson():
    lines = run("lesson.py").stdout.splitlines()
    assert lines[0] == "answer to A"
    assert seconds(lines[1]) > 2 * seconds(lines[2])
    assert lines[2].endswith("['answer to A', 'answer to B', 'answer to C']")
    assert seconds(lines[3]) > 2 * seconds(lines[4])
    assert 0.6 <= seconds(lines[5]) < 1
    assert lines[6:] == [
        "too slow, we stop",
        "order: tea",
        "order: coffee",
        "order: juice",
        "done: tea",
        "done: coffee",
        "done: juice",
    ]


def test_server():
    lines = run("server.py").stdout.splitlines()
    assert lines[0] == "answer to user 0 ... answer to user 19"
    assert lines[1] == "batches: [8, 8, 4]"
    assert 0.6 <= seconds(lines[2]) < 2
