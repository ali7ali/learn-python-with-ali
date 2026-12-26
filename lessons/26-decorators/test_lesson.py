"""Checks that the results shown in lesson 26 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_answers():
    lines = run("answers.py")
    assert lines[3].startswith("sleep: 0.")
    assert lines[:3] + lines[4:] == [
        "predict: call 1",
        "predict: call 2",
        "6 8",
        "calculating 4",
        "16",
        "16",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "start",
        "training",
        "end",
        "start",
        "testing",
        "end",
        "layer (5,) {} -> 10",
        "layer (5,) {'weight': 3} -> 15",
        "layer",
        "open data",
        "working",
        "close data",
        "832040 31",
    ]


def test_no_grad():
    assert run("no_grad.py") == ["inside: False", "after: True", "evaluate: False", "after: True"]


def test_slow_fib():
    assert run("slow_fib.py") == ["832040 2692537"]


def test_times():
    seconds = [float(line.split()[1]) for line in run("timer.py")]
    assert 0.2 <= seconds[0] < 0.5 <= seconds[1] < 1
    assert run("timer.py")[0].startswith("load_data: ")


def test_forgotten_return():
    def wrong(function):
        def wrapper(x):
            function(x)

        return wrapper

    assert wrong(abs)(-3) is None


def test_crash():
    result = subprocess.run(
        [sys.executable, HERE / "crash.py"], capture_output=True, text=True, check=False
    )
    assert result.stdout.splitlines() == ["open test", "close test"]
    assert result.stderr.splitlines()[-1] == "ZeroDivisionError: division by zero"
