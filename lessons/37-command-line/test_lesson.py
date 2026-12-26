"""Checks that the results shown in lesson 37 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def program(name: str, *arguments: str) -> tuple[str, str]:
    result = subprocess.run(
        [sys.executable, HERE / name, *arguments], capture_output=True, text=True, check=False
    )
    return result.stdout, result.stderr


def test_hello():
    assert program("hello.py", "Sara", "--times", "2")[0] == "Hello, Sara!\nHello, Sara!\n"
    assert "invalid int value: 'two'" in program("hello.py", "Sara", "--times", "two")[1]


def test_levels():
    assert program("levels.py")[1].splitlines() == [
        "INFO epoch 1 loss 0.51",
        "WARNING 3 records were empty",
        "ERROR the file is missing",
    ]


def test_train():
    settings = str(HERE / "small.toml")
    lines = program("train.py", "story.txt", "--config", settings, "--lr", "0.5")[1].splitlines()
    assert lines[0] == "INFO data story.txt, settings {'lr': 0.5, 'batch_size': 8}"
    assert lines[-1] == "INFO epoch 3 loss 0.216"
    lines = program("train.py", "story.txt", "--config", settings, "--epochs", "1")[1].splitlines()
    assert "'lr': 0.1," in lines[0]
    assert lines[-1] == "WARNING the loss is still high"


def test_answers():
    output, log = program("answers.py", str(HERE / "story.txt"), "--top", "2", "--lower")
    assert output.splitlines() == ["the 3", "sat 2"]
    assert log == "INFO 11 words\n"
    assert "no such file" in program("answers.py", "nothing.txt")[1]
