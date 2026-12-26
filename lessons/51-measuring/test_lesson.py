"""Checks that the results shown in lesson 51 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(*arguments: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", *arguments],
        cwd=HERE,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    lines = run("answers.py")
    assert lines[2] == "28.0 82.0"
    number = int(lines[3].split()[1])
    source = (HERE / "answers.py").read_text(encoding="utf-8").splitlines()
    assert source[number - 1].startswith("large =")


def test_compare():
    slow, fast, result = run("compare.py")
    assert float(slow.split()[1]) > 20 * float(fast.split()[1])
    assert result == "same result: True"


def test_lesson():
    lines = run("lesson.py")
    plus, join = [float(line.split()[1]) for line in lines[2:4]]
    assert plus > 5 * join
    assert abs(int(lines[4]) - 800_056) < 100
    assert float(lines[5].split()[1]) > 35
    assert float(lines[6].split()[1]) < 0.01


def test_the_profiler_finds_index():
    lines = run("-m", "cProfile", "-s", "tottime", "prepare.py")
    assert lines[0] == "20000 tokens"
    first = next(i for i, line in enumerate(lines) if "ncalls" in line) + 1
    assert "'index' of 'list'" in lines[first]
    assert lines[first].split()[0] == "20000"


def test_training():
    data, model = run("training.py")
    assert data.split()[-1] in {"79%", "80%", "81%"}
    assert model.startswith("model")
