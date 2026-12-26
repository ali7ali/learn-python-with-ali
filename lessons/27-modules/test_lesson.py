"""Checks that the results shown in lesson 27 are real."""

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
    assert run("answers.py") == ["True", "29", "True"]


def test_lesson():
    assert run("lesson.py") == [
        "my name is tools",
        "Attention...",
        "100",
        "Hello",
        "3 cat",
        "['check', 'train', 'test']",
        "180",
        "2027-04-11",
        "01 January 2027",
        "0.7 0.7",
    ]


def test_main():
    assert run("main.py") == ["[('the', 3), ('sat', 2)]"]


def test_tools():
    assert run("tools.py") == ["my name is __main__", "Attention..."]


def test_import_or_run():
    result = subprocess.run(
        [sys.executable, "-c", "import tools"], cwd=HERE, capture_output=True, text=True, check=True
    )
    assert result.stdout == "my name is tools\n"


def test_own_file_hides_random(tmp_path):
    (tmp_path / "random.py").write_text("import random\nprint(random.randint(1, 6))\n")
    result = subprocess.run(
        [sys.executable, tmp_path / "random.py"], capture_output=True, text=True, check=False
    )
    assert "has no attribute 'randint'" in result.stderr
