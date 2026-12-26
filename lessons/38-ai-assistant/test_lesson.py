"""Checks that the results shown in lesson 38 are real."""

import shutil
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


def test_unique():
    assert run("unique.py") == ["['b', 'a', 'c']", "True but the order is luck"]


def fails(folder: Path) -> str:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=folder,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


def test_first_version_fails():
    output = fails(HERE / "example")
    assert "FAILED test_windows.py::test_nothing_is_lost" in output
    assert "2 failed, 2 passed" in output


def test_fixed_version_passes(tmp_path):
    folder = tmp_path / "example"
    shutil.copytree(HERE / "example", folder)
    shutil.copy(folder / "windows_fixed.py", folder / "windows.py")
    assert "4 passed" in fails(folder)


def test_answers():
    subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", HERE / "answers.py"], check=True
    )
