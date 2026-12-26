"""Checks that the results shown in lesson 71 are real."""

import subprocess
import sys
from pathlib import Path

import pytest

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
        "{'name': 'Gentoo', 'fact': 'a flat bill'}",
        "404 {'detail': \"I don't know Eagle\"}",
        "['Adelie', 'Chinstrap']",
        "['Adelie', 'Chinstrap'] 422",
    ]


def test_lesson():
    assert run("lesson.py").splitlines() == [
        "200 {'status': 'ok'}",
        "200 {'species': 'Adelie'}",
        "422 ['body', 'depth'] Field required",
        "422 ['body', 'length'] Input should be a valid number, unable to parse string as a number",
        "422 ['body', 'length'] Input should be greater than 0",
        "['/health', '/guess']",
        "405 404",
    ]


def test_model_app():
    assert run("model_app.py").splitlines() == [
        "loading the model",
        "200 ['HELLO']",
        "200 ['ONE', 'TWO']",
        "422 refused",
        "cleaning up",
    ]


def test_ask_over_the_network():
    """Start the real server, and ask it like in the lesson."""
    command = [sys.executable, "-m", "uvicorn", "app:app", "--port", "8000"]
    with subprocess.Popen(command, cwd=HERE, stderr=subprocess.PIPE, text=True) as server:
        try:
            for line in server.stderr:
                if "running on" in line or "in use" in line:
                    break
            if "in use" in line:
                pytest.skip("another program uses port 8000")
            assert run("ask.py") == "{'species': 'Gentoo'}\n"
        finally:
            server.terminate()
            server.stderr.read()
