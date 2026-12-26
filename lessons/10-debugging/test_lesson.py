"""Checks that the results shown in lesson 10 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, typed: str = "") -> str:
    return subprocess.run(
        [sys.executable, HERE / name], input=typed, capture_output=True, text=True, check=True
    ).stdout


def test_the_bug_and_the_fix():
    assert run("accuracy.py") == "Accuracy: 0.2\n"
    assert run("accuracy_fixed.py") == "Accuracy: 0.8\n"


def test_print_shows_the_bug():
    assert run("accuracy_print.py").splitlines() == [
        "answer='1' guess='1' correct=1",
        "answer='0' guess='0' correct=1",
        "answer='1' guess='0' correct=1",
        "answer='1' guess='1' correct=1",
        "answer='0' guess='0' correct=1",
        "Accuracy: 0.2",
    ]


def test_debugger():
    output = run("accuracy_stop.py", "p correct\nc\np correct\nc\nc\nc\nc\n")
    assert "-> breakpoint()" in output
    assert output.count("(Pdb) 1\n") == 2
    assert output.endswith("Accuracy: 0.2\n")


def test_two_characters_show_the_bug_and_one_does_not():
    source = (HERE / "accuracy.py").read_text(encoding="utf-8")
    for text, expected in [("1", "1.0"), ("10", "0.5")]:
        code = source.replace('"10110"', f'"{text}"').replace('"10010"', f'"{text}"')
        result = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True, check=True
        )
        assert result.stdout == f"Accuracy: {expected}\n"


def test_exercise_and_answers():
    assert run("exercise.py") == "1 + 2 + 3 = 3\n"
    assert run("answers.py").splitlines() == [
        "number=1 total=1",
        "number=2 total=3",
        "1 + 2 + 3 = 6",
        "Letter a: 1",
    ]
