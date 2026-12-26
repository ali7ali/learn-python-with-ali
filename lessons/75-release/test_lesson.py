"""Checks that the results shown in lesson 75 are real."""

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


def test_example():
    assert run("example.py").splitlines() == [
        "best: fast, loss 0.0099",
    ]


def test_answers():
    run("example.py")
    assert run("answers.py").splitlines() == [
        "/api/runs 3",
        "/api/runs?status=done 3",
        "/api/runs?status=failed 0",
    ]
    for name in ["loss", "log"]:
        assert (HERE / "out" / f"{name}.png").read_bytes().startswith(b"\x89PNG")


def test_its_own_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert "17 passed" in result.stdout
