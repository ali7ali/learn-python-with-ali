"""Checks that the results shown in lesson 39 are real."""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def test_the_tool(tmp_path):
    code = "from textset.cli import main; raise SystemExit(main())"
    result = subprocess.run(
        [sys.executable, "-c", code, HERE / "raw", tmp_path],
        env={**os.environ, "PYTHONPATH": str(HERE / "src")},
        capture_output=True,
        text=True,
        check=True,
    )
    numbers = [line.split() for line in result.stdout.splitlines()]
    assert numbers == [
        ["files", "3"],
        ["paragraphs", "12"],
        ["duplicates", "2"],
        ["train", "7"],
        ["test", "3"],
        ["words", "124"],
    ]
    lines = (tmp_path / "test.jsonl").read_text(encoding="utf-8").splitlines()
    assert json.loads(lines[1])["text"].startswith("The baker sells warm bread,")


def test_its_own_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert "10 passed" in result.stdout
