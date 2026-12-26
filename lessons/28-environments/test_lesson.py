"""Checks that the results shown in lesson 28 are real."""

import subprocess
import sys
import tomllib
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


def test_versions():
    assert run("versions.py")[0] == f"Python {sys.version.split()[0]}"


def test_example_project():
    project = tomllib.loads((HERE / "example" / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["project"]["dependencies"] == ["numpy>=2.5.5"]
    assert project["dependency-groups"]["dev"] == ["pytest>=9.2.0"]
