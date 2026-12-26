"""Checks that the results shown in lesson 54 are real."""

import subprocess
import sys
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> str:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        cwd=HERE,
    )
    return result.stdout


def test_answers():
    assert run("answers.py").splitlines() == [
        "8500 6200.0",
        "['prices = [3, 4, 5]', 'total = sum(prices)', 'total']",
        "hours = [7, 6, 8, 5, 9]",
        "sum(hours) / len(hours)",
    ]


def test_look_inside():
    assert run("look_inside.py").splitlines() == [
        "['cells', 'metadata', 'nbformat', 'nbformat_minor']",
        "code 1 ['prices = [3, 4, 5]']",
        "code 5 ['total']",
        "code 4 ['total = sum(prices)']",
    ]


def test_check_order():
    lines = run("check_order.py", "first.ipynb", "broken.ipynb").splitlines()
    assert lines == ["first.ipynb not run yet", "broken.ipynb NOT in order: [1, 5, 4]"]


def run_all(path: Path):
    """Restart, and run every cell from top to bottom."""
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=60).execute()
    return notebook


def test_first_notebook_runs():
    outputs = run_all(HERE / "first.ipynb").cells[2].outputs
    assert outputs[0]["data"]["text/plain"] == "7.0"


def test_broken_notebook_stops():
    with pytest.raises(CellExecutionError, match="name 'total' is not defined"):
        run_all(HERE / "broken.ipynb")


def test_repaired_notebook_runs():
    run("answers.py")
    outputs = run_all(HERE / "out" / "repaired.ipynb").cells[2].outputs
    assert outputs[0]["data"]["text/plain"] == "12"
