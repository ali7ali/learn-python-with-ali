"""Checks that the results shown in lesson 64 are real."""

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
        "day",
        "2026-10-01    3",
        "2026-10-02    4",
        "2026-10-03    6",
        "2026-10-04    2",
        "2026-10-05    1",
        "Name: cups, dtype: int64",
        "drink",
        "coffee    24.5",
        "juice     12.0",
        "tea       12.0",
        "Name: total, dtype: float64",
        "    city  cups  percent",
        "0  Dubai     2     22.0",
        "1  Cairo     1     20.0",
        "2  Dubai     3     33.0",
    ]


def test_lesson():
    lines = [line.rstrip() for line in run("lesson.py").splitlines()]
    assert lines == [
        "city",
        "Berlin    2",
        "Cairo     5",
        "Dubai     9",
        "Name: cups, dtype: int64",
        "        orders  cups  largest",
        "city",
        "Berlin       2     2        1",
        "Cairo        2     5        4",
        "Dubai        4     9        3",
        "   order   drink  cups  price  total",
        "0      1     tea     2    2.0    4.0",
        "1      2  coffee     1    3.5    3.5",
        "2      3  coffee     3    3.5   10.5",
        "8 8",
        "   drink     _merge",
        "8  water  left_only",
        "drink   coffee  juice  tea",
        "city",
        "Berlin     3.5    4.0  0.0",
        "Cairo      3.5    0.0  8.0",
        "Dubai     17.5    8.0  4.0",
        "     city   drink  total",
        "0  Berlin  coffee    3.5",
        "1   Cairo  coffee    3.5",
        "2   Dubai  coffee   17.5",
    ]


def test_runs():
    lines = [line.rstrip() for line in run("runs.py").splitlines()]
    assert lines == [
        "  model  seed  accuracy",
        "0     A     1      85.3",
        "3     B     1      84.1",
        "6     C     1      81.2",
        "       mean  std   min   max  count",
        "model",
        "A      82.8  3.3  79.1  85.3      3",
        "B      84.2  0.3  83.9  84.5      3",
        "C      80.8  0.4  80.4  81.2      3",
    ]


def test_with_polars():
    assert run("with_polars.py").splitlines() == [
        "shape: (3, 2)",
        "┌────────┬───────┐",
        "│ city   ┆ total │",
        "│ ---    ┆ ---   │",
        "│ str    ┆ f64   │",
        "╞════════╪═══════╡",
        "│ Dubai  ┆ 29.5  │",
        "│ Cairo  ┆ 11.5  │",
        "│ Berlin ┆ 7.5   │",
        "└────────┴───────┘",
    ]
