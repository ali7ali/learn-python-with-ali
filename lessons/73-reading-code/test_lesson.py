"""Checks that the results shown in lesson 73 are real."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("torch")

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> str:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        env={**os.environ, "OMP_NUM_THREADS": "1"},  # a small model is faster with one thread
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout


def test_answers():
    assert run("answers.py").splitlines() == [
        "27 [18, 15, 13, 5] rome",
        "1 15035",
        "2 27739",
        "4 53147",
        "IndexError: index out of range in self",
    ]


def test_shapes():
    assert run("shapes.py").splitlines() == [
        "input                (32, 16)",
        "tokens               (32, 16, 32)",
        "places               (16, 32)",
        "blocks.0.norm1       (32, 16, 32)",
        "blocks.0.attention.qkv (32, 16, 96)",
        "blocks.0.attention.proj (32, 16, 32)",
        "blocks.0.attention   (32, 16, 32)",
        "blocks.0.norm2       (32, 16, 32)",
        "blocks.0.mlp.0       (32, 16, 128)",
        "blocks.0.mlp.1       (32, 16, 128)",
        "blocks.0.mlp.2       (32, 16, 32)",
        "blocks.0.mlp         (32, 16, 32)",
        "blocks.0             (32, 16, 32)",
        "blocks               (32, 16, 32)",
        "norm                 (32, 16, 32)",
        "head                 (32, 16, 27)",
    ]


def test_real_code_is_one_line():
    assert "return F.linear(input, self.weight, self.bias)" in run("real.py")


def last_loss(*arguments: str) -> float:
    lines = run("tinygpt/train.py", "--max_steps", "600", *arguments).splitlines()
    assert lines[1].startswith("step    0  loss 3.")
    return float(lines[-1].split()[-1])


def test_train_change_and_sample():
    """The digits depend on the computer, so we only check the direction."""
    one_layer = last_loss("--n_layer", "1")
    two_layers = last_loss()
    assert two_layers < one_layer < 2.5
    assert len(run("tinygpt/sample.py", "--temperature", "0.5").splitlines()) == 8


def test_all_cities_use_simple_letters():
    names = (HERE / "tinygpt" / "cities.txt").read_text(encoding="utf-8").split()
    assert len(names) == len(set(names)) == 278
    assert all(name.isascii() and name.isalpha() and name.islower() for name in names)
