"""Checks that the results shown in lesson 67 are real."""

import subprocess
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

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
    lines = [line.rstrip() for line in run("answers.py").splitlines()]
    assert lines == [
        "sex        female    male",
        "species",
        "Adelie     3369.0  4043.0",
        "Chinstrap  3527.0  3939.0",
        "Gentoo     4680.0  5485.0",
        "0.87",
        "Adelie 0.47",
        "Chinstrap 0.64",
        "Gentoo 0.7",
        "island     Biscoe  Dream  Torgersen",
        "species",
        "Adelie         44     56         52",
        "Chinstrap       0     68          0",
        "Gentoo        124      0          0",
    ]


def test_explore():
    lines = [line.rstrip() for line in run("explore.py").splitlines()]
    assert lines == [
        "(344, 8)",
        "species",
        "Adelie       152",
        "Gentoo       124",
        "Chinstrap     68",
        "Name: count, dtype: int64",
        "species               0",
        "island                0",
        "bill_length_mm        2",
        "bill_depth_mm         2",
        "flipper_length_mm     2",
        "body_mass_g           2",
        "sex                  11",
        "year                  0",
        "dtype: int64",
        "344 342",
        "           length  depth",
        "species",
        "Adelie       38.8   18.3",
        "Chinstrap    48.8   18.4",
        "Gentoo       47.5   15.0",
        "-0.24",
        "Adelie 0.39",
        "Chinstrap 0.65",
        "Gentoo 0.64",
        "look 239 92.1%",
        "test 103 88.3%",
        "always Adelie: 41.7%",
    ]


def test_notebook_runs_again():
    notebook = nbformat.read(HERE / "penguins.ipynb", as_version=4)
    client = NotebookClient(notebook, timeout=120, resources={"metadata": {"path": str(HERE)}})
    client.execute()
    assert notebook.cells[-2].outputs[0]["text"] == "88.3% of 103 penguins\n"
