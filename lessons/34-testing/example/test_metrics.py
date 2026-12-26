"""Tests for metrics.py. Run in this folder: uv run pytest"""

import pytest
from metrics import accuracy, softmax


def test_half_correct():
    assert accuracy([1, 0, 1, 1], [1, 1, 1, 0]) == 0.5


@pytest.mark.parametrize(
    ("predictions", "targets", "expected"),
    [
        ([1], [1], 1.0),
        ([1], [0], 0.0),
        ([], [], 0.0),
    ],
)
def test_edge_cases(predictions, targets, expected):
    assert accuracy(predictions, targets) == expected


def test_different_lengths():
    with pytest.raises(ValueError, match="same length"):
        accuracy([1, 0], [1])


def test_softmax_adds_up_to_one():
    assert sum(softmax([2.0, 1.0, 0.1])) == pytest.approx(1.0)


def test_softmax_survives_large_scores():
    assert softmax([1000.0, 1000.0]) == [0.5, 0.5]
