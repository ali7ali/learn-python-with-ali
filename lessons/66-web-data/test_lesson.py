"""Checks that the results shown in lesson 66 are real."""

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
        "['Book 11', 'Book 12', 'Book 13']",
        "25",
        "asking the server",
        "1",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "200 True",
        "{'id': 1, 'title': 'Book 1'} 10",
        "books?page=3",
        "5",
        "404",
        "HTTPError 404 Client Error: Not Found fo",
        "503, wait 0.1 s",
        "503, wait 0.2 s",
        "{'message': 'finally'}",
        "429, wait 1.0 s",
        "{'message': 'thank you for waiting'}",
        "25 {'id': 25, 'title': 'Book 25'}",
    ]


def test_model_needs_a_key(monkeypatch):
    monkeypatch.delenv("PRACTICE_KEY", raising=False)
    assert run("ask_model.py").splitlines() == ["401", "{'error': 'wrong or missing key'}"]
    monkeypatch.setenv("PRACTICE_KEY", "my-secret-key")
    assert run("ask_model.py").splitlines()[0] == "200"
