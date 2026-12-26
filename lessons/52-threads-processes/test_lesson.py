"""Checks that the results shown in lesson 52 are real."""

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


def seconds(line: str) -> float:
    return float(line.split(" s")[0].split()[-1])


def test_answers():
    assert run("answers.py") == ["['A', 'B', 'C']", "True", "1000"]


def test_calculating():
    # The times depend on the computer, so we only check that everything runs
    lines = run("calculating.py")
    assert lines[0] in {"GIL: True", "GIL: False"}
    names = ["one by one", "4 threads", "4 processes"]
    assert len(lines) == 4
    assert all(line.startswith(name) for line, name in zip(lines[1:], names, strict=True))


def test_loader():
    without, with_workers = run("loader.py")
    assert seconds(without) > 2.5 * seconds(with_workers)


def test_race():
    assert run("race.py") == ["add_ten 110", "add_ten_safely 120"]


def test_waiting():
    one_by_one, threads, result = run("waiting.py")
    assert seconds(one_by_one) > 4 * seconds(threads)
    assert result == "True file0 is here"
