"""Checks that the results shown in lesson 70 are real."""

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


def test_lesson():
    lines = [line.rstrip() for line in run("lesson.py").splitlines()]
    assert lines == [
        "True",
        "Settings(neighbors=5, scale=False, test_part=0.3, seed=0)",
        "Settings(neighbors=1, scale=False, test_part=0.3, seed=0)",
        "30 runs",
        "                  mean    std    min    max",
        "scale neighbors",
        "False 1          0.829  0.050  0.765  0.892",
        "      5          0.774  0.020  0.745  0.794",
        "      25         0.745  0.036  0.706  0.804",
        "True  1          0.978  0.016  0.951  0.990",
        "      5          0.988  0.004  0.980  0.990",
        "      25         0.982  0.004  0.980  0.990",
        "Settings(neighbors=1, scale=True, test_part=0.3, seed=2)",
        "0.9902 0.9902",
    ]


def test_answers():
    assert run("answers.py").splitlines() == [
        "0.762 0.99 20",
        "Settings.__init__() got an unexpected keyword argument",
        "True",
    ]


def test_no_seed_gives_three_results():
    results = [float(line) for line in run("no_seed.py").splitlines()]
    assert len(results) == 3
    assert all(0.5 < result < 1 for result in results)
