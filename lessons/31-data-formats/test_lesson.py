"""Checks that the results shown in lesson 31 are real."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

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
        '{"name": "tiny", "layers": 4}',
        '{"model": "small", "loss": 0.42, "epochs": 10}',
        '{"model": "medium", "loss": 0.27, "epochs": 20}',
        '{"model": "large", "loss": 0.19, "epochs": 20}',
        "{'good': 2, 'bad': 1}",
    ]


def test_check_data():
    assert run("check_data.py") == ["line 2: empty text", "line 3: no answer", "2 good examples"]


def test_lesson():
    assert run("lesson.py") == [
        '{"name": "tiny", "layers": 2, "dropout": null, "bias": true}',
        "True",
        "{",
        '  "name": "tiny",',
        '  "layers": 2,',
        '  "dropout": null,',
        '  "bias": true',
        "}",
        '{"word": "\\u0645\\u0631\\u062d\\u0628\\u0627"}',
        '{"word": "مرحبا"}',
        '{"text": "I love it", "label": 1}',
        '{"text": "Not good", "label": 0}',
        "[1, 0]",
        "{'model': 'small', 'loss': '0.42', 'epochs': '10'}",
        "0.42",
        "model,note",
        'small,"fast, but simple"',
        "",
    ]


def test_errors_on_screen():
    with pytest.raises(json.JSONDecodeError):
        json.loads("{'name': 'tiny'}")
    with pytest.raises(json.JSONDecodeError):
        json.loads('{"a": 1}\n{"a": 2}')
