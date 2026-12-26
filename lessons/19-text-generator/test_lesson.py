"""Checks that the results shown in lesson 19 are real."""

import runpy
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, HERE / name], capture_output=True, text=True, check=True
    )
    return result.stdout.splitlines()


def test_generator():
    assert run("generate.py") == [
        "['filena', 'emia', 'harada', 'semarta', 'sara', 'ja', 'cleomar', 'na']",
        "7 of 8 are new",
    ]


def test_look():
    output = run("look.py")
    assert output[0] == "Counter({'i': 3})"
    assert output[2] == "{'.': 0.6666666666666666, 'm': 0.3333333333333333}"


def test_without_counts():
    assert run("without_counts.py") == ["['grrwe', 'fdftd', 'nfhlv', 'pahdw']"]


def test_counts_after_a():
    values = runpy.run_path(str(HERE / "generate.py"))
    row = values["counts"]["a"]
    assert len(set(values["NAMES"])) == 64
    assert row.most_common(4) == [(".", 41), ("r", 15), ("n", 8), ("m", 5)]
    assert sum(row.values()) == 82


def test_two_letters():
    assert run("two_letters.py")[-1] == "Two letters: ['elina', 'simara', 'bentina', 'mila']"


def test_answers():
    first, second = run("answers.py")
    assert first.count("'m") == 6
    assert second.count(",") == 5
