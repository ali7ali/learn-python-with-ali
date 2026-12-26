"""Checks that the results shown in lesson 69 are real."""

import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("torch")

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
        "torch.Size([1, 3, 28, 28]) torch.float32 True",
        "torch.Size([4, 2])",
        "(32, 10, 64) torch.float32 cpu 81920 bytes",
    ]


def test_same():
    assert run("same.py").splitlines() == [
        "(2, 10, 16) torch.Size([2, 10, 16]) torch.Size([2, 10, 16])",
        "True",
        "True",
    ]


def test_lesson():
    lines = run("lesson.py").splitlines()
    assert lines[0] == "torch.Size([2, 3]) tensor(21.) tensor([2.5000, 3.5000, 4.5000])"
    assert lines[1] == "tensor([99,  2,  3]) tensor([1, 2, 3])"
    text = "\n".join(lines)
    for message in [
        "expected m1 and m2 to have the same dtype, but got: double != float",
        "mat1 and mat2 shapes cannot be multiplied (2x3 and 2x3)",
        "Tensor on device meta is not on the expected device cpu!",
    ]:
        assert message in text
