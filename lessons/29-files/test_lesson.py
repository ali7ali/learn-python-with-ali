"""Checks that the results shown in lesson 29 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.splitlines()


def test_answers():
    assert run("answers.py") == ["(10, 68, 355)", "0.3", "['story.txt', 'log.txt']"]


def test_lesson():
    assert run("lesson.py") == [
        "'first line\\nsecond line\\n'",
        "1 first line",
        "2 second line",
        "3 third line",
        "log.txt log .txt",
        "True data",
        "epoch 1: loss 0.9",
        "log.txt 54",
        "story.txt 355",
    ]


def test_split():
    assert run("split.py") == ["train.txt 8 lines", "test.txt 2 lines"]


def test_big_file():
    output = run("big_file.py")
    assert output[0] == "3500000 words, all at once"
    assert int(output[1].split()[0]) > 100
    assert output[2] == "3500000 words, line by line"
    assert output[3] == "True less than 1 MB"
