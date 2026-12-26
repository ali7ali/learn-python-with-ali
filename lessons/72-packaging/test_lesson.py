"""Checks that the results shown in lesson 72 are real."""

import shutil
import subprocess
import sys
import zipfile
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
        "0.2.0 1.4.3 2.0.0",
    ]


def test_its_own_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert "5 passed" in result.stdout


@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv")
def test_build(tmp_path):
    subprocess.run(["uv", "build", "--out-dir", tmp_path], cwd=HERE, check=True)
    (wheel,) = tmp_path.glob("*.whl")
    names = zipfile.ZipFile(wheel).namelist()
    assert "penguin_rule/rule.py" in names
    assert not any("test" in name for name in names)


def test_github_file_has_the_commands_of_the_lesson():
    text = (HERE / "github" / "tests.yml").read_text(encoding="utf-8")
    for command in ["uv sync --locked", "uv run ruff check", "uv run pytest"]:
        assert f"- run: {command}" in text
