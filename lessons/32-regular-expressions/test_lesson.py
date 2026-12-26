"""Checks that the results shown in lesson 32 are real."""

import re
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
    assert run("answers.py") == [
        "['#python', '#ai']",
        "Call <PHONE> or room 12",
        "(300, 1.25) None",
    ]


def test_lesson():
    assert run("lesson.py") == [
        "['epoch', 'epoch', 'epoch']",
        "['1', '0', '9', '2', '2']",
        "['1', '0', '92', '2']",
        "['0.92', '0.51', '0.08']",
        "['color', 'colour']",
        "['Ali', 'Sara', 'Python']",
        "[',', '!', '?']",
        "[('1', '0.92'), ('2', '0.51'), ('10', '0.08')]",
        "1 0.92",
        "None",
        "Too many spaces. Write to sara@example.com!",
        "Too   many    spaces.  Write to <EMAIL>!",
        "30.06.2027",
        "['<b>one</b> and <b>two</b>']",
        "['one', 'two']",
    ]


def test_tokenize_text():
    assert run("tokenize_text.py") == [
        "['Hello,', 'world!', 'It', 'costs', '25', 'dollars.']",
        "['Hello', ',', ' world', '!', ' It', ' costs', ' 25', ' dollars', '.']",
        "True",
    ]


def test_mistakes_on_screen():
    assert re.findall(r"3.14", "3.14 3x14") == ["3.14", "3x14"]
    assert re.findall(r"3\.14", "3.14 3x14") == ["3.14"]
    assert re.match(r"loss", "the loss") is None
    assert re.search(r"loss", "the loss") is not None
