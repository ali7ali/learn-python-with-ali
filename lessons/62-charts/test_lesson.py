"""Checks that the results shown in lesson 62 are real."""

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
        "2 lines",
        "7 comes most often",
        "log log",
    ]


def test_loss():
    assert run("loss.py").splitlines() == [
        "best epoch: 25",
    ]


def test_all_charts_are_saved():
    run("lesson.py")
    run("honest.py")
    for name in ["line", "scatter", "bars", "histogram", "labels", "honest"]:
        assert (HERE / "out" / f"{name}.png").stat().st_size > 5000
