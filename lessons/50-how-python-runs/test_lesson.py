"""Checks that the results shown in lesson 50 are real."""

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
    lines = run("answers.py")
    assert lines[0] == "True"
    as_list, as_array = [int(number) for number in lines[1].split()]
    assert as_list > 4 * as_array
    assert lines[2:] == ["free one", "end of work two", "free two"]


def test_bytecode():
    text = "\n".join(run("bytecode.py"))
    assert "BINARY_OP" in text
    if sys.version_info[:2] == (3, 14):
        assert "LOAD_FAST_BORROW_LOAD_FAST_BORROW" in text


def test_lesson():
    lines = run("lesson.py")
    assert lines[1] == "28 24"
    assert lines[2:] == [
        "two names",
        "one name",
        "free: first",
        "no name",
        "still there",
        "free: x",
        "free: y",
        "done",
    ]


def test_big_orders_are_faster():
    seconds = [float(line.split(":")[1].split()[0]) for line in run("orders.py")]
    assert seconds[0] > 10 * seconds[1] > 10 * seconds[2]


def test_three_sums():
    loop, built_in, with_numpy = [float(line.split()[1]) for line in run("three_sums.py")]
    assert loop > built_in > with_numpy
