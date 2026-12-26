"""Checks that the results shown in lesson 55 are real."""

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
        "[ 3.1  6.2 13.1 26.2]",
        "(8, 8) 32",
        "[[0 1 0 1 0 1 0 1]",
        " [1 0 1 0 1 0 1 0]]",
        "[[0.  0.2]",
        " [0.4 1. ]] float32",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "[21.5 25.  30.5]",
        "[43. 50. 61.]",
        "[21.5, 25.0, 30.5, 21.5, 25.0, 30.5]",
        "(2, 3) 2 6",
        "int64 float64",
        "[1.  2.5 3. ]",
        "[-56 -16]",
        "[0. 0. 0.]",
        "[[1. 1. 1.]",
        " [1. 1. 1.]]",
        "[0 2 4 6 8]",
        "[0.   0.25 0.5  0.75 1.  ]",
        "[70.7 77.  86.9]",
        "[22.5 27.  33.5]",
        "[4.64 5.   5.52]",
        "[False  True  True]",
        "['cool' 'warm' 'warm']",
    ]


def test_model_size():
    assert run("model_size.py").splitlines() == [
        "8000",
        "4000",
        "2000",
        "float32 28.0 GB",
        "float16 14.0 GB",
        "(28, 28) (32, 28, 28) uint8",
    ]


def test_numpy_is_much_faster():
    slow, fast = [float(line.split()[1]) for line in run("speed.py").splitlines()[:2]]
    assert slow > 5 * fast
