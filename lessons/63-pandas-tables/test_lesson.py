"""Checks that the results shown in lesson 63 are real."""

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
        "   order  stars",
        "1      2    4.0",
        "5      6    2.0",
        "weekday",
        "Thursday    2",
        "Friday      2",
        "Name: count, dtype: int64",
        "(8, 7)",
    ]


def test_chained():
    assert run("chained.py").splitlines() == [
        "[2, 1]",
        "['ChainedAssignmentError']",
        "[100, 1]",
        "[100, 1]",
    ]


def test_lesson():
    lines = [line.rstrip() for line in run("lesson.py").splitlines()]
    assert lines == [
        "   order        day    city   drink  cups  stars",
        "0      1 2026-10-01   Dubai     tea     2    5.0",
        "1      2 2026-10-01   Cairo  coffee     1    4.0",
        "2      3 2026-10-02  dubai   coffee     3    NaN",
        "(8, 6)",
        "<class 'pandas.DataFrame'>",
        "RangeIndex: 8 entries, 0 to 7",
        "Data columns (total 6 columns):",
        " #   Column  Non-Null Count  Dtype",
        "---  ------  --------------  -----",
        " 0   order   8 non-null      int64",
        " 1   day     8 non-null      datetime64[us]",
        " 2   city    7 non-null      str",
        " 3   drink   8 non-null      str",
        " 4   cups    8 non-null      int64",
        " 5   stars   6 non-null      float64",
        "dtypes: datetime64[us](1), float64(1), int64(2), str(2)",
        "memory usage: 516.0 bytes",
        "16",
        "    drink  cups",
        "0     tea     2",
        "1  coffee     1",
        "tea coffee",
        "   order        day    city   drink  cups  stars",
        "2      3 2026-10-02  dubai   coffee     3    NaN",
        "4      5 2026-10-03   Cairo     Tea     4    5.0",
        "   order        day    city   drink  cups  stars",
        "1      2 2026-10-01   Cairo  coffee     1    4.0",
        "7      8 2026-10-05  berlin  coffee     1    NaN",
        "drink",
        "coffee    4",
        "juice     2",
        "tea       1",
        "Tea       1",
        "Name: count, dtype: int64",
        "<StringArray>",
        "['Dubai', 'Cairo', 'Berlin', nan]",
        "Length: 4, dtype: str",
        "str",
        "order    0",
        "day      0",
        "city     1",
        "drink    0",
        "cups     0",
        "stars    2",
        "dtype: int64",
        "3.8333333333333335",
        "8 6",
        "    drink  cups  total",
        "2  coffee     3   9.45",
        "6   juice     2   8.00",
        "4     tea     4   7.20",
    ]


def test_training_data():
    assert run("training_data.py").splitlines() == [
        "1 without text",
        "2 twice",
        "                     text  words",
        "5                      ok      1",
        "4              Works well      2",
        "1    Broke after two days      4",
        "0       I love this phone      4",
        "6  The screen is too dark      5",
        "label",
        "good    0.6",
        "bad     0.4",
        "Name: proportion, dtype: float64",
    ]
