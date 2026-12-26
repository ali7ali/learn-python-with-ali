"""Checks that the results shown in lesson 45 are real."""

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def test_demo():
    result = subprocess.run(
        [sys.executable, HERE / "demo.py"],
        env={**os.environ, "PYTHONPATH": str(HERE / "src")},
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.splitlines() == [
        "(2, 3) [1, 2, 3, 4, 5, 6]",
        "Array([[1, 2, 3], [4, 5, 6]])",
        "6 Array([4, 5, 6]) 4",
        "Array([[2, 4, 6], [8, 10, 12]])",
        "Array([[10, 20, 30], [40, 50, 60]])",
        "Array([[4, 5], [10, 11]]) (2, 2)",
        "Array([[1, 4], [2, 5], [3, 6]])",
        "ValueError: row 1 has the shape (1,), but row 0 has (2,)",
        "IndexError: index 5 is outside, the size is 2",
        "ValueError: shapes (2, 3) and (3, 2) don't match",
        "ValueError: (2, 3) @ (2, 3): 3 columns need 3 rows, not 2",
        "Array([[2.5, 5.0], [1.0, 0.0]])",
        "False",
        "Array([[0.006000000000000001]]) Array([[0.006]])",
        "True",
    ]


def test_its_own_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert "48 passed" in result.stdout
