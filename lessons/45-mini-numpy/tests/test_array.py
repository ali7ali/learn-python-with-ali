"""Tests: small examples, clear errors, the rules of matrix math, and the real NumPy."""

import random

import numpy as np
import pytest
from mininp import Array


def table(rows, columns, seed):
    """A table with random whole numbers. The same seed gives the same table."""
    dice = random.Random(seed)
    return Array([[dice.randint(-9, 9) for _ in range(columns)] for _ in range(rows)])


def test_shape():
    assert Array([[1, 2, 3], [4, 5, 6]]).shape == (2, 3)
    assert Array([1, 2]).shape == (2,)


def test_uneven_rows():
    with pytest.raises(ValueError, match="row 1 has the shape"):
        Array([[1, 2], [3]])


def test_index():
    a = Array([[1, 2, 3], [4, 5, 6]])
    assert a[1, 2] == 6
    assert a[-1] == Array([4, 5, 6])
    with pytest.raises(IndexError, match="index 2 is outside"):
        a[2]


def test_plus_and_times():
    a = Array([[1, 2], [3, 4]])
    assert a + a == a * 2 == 2 * a
    with pytest.raises(ValueError, match="don't match"):
        a + Array([1, 2, 3])


def test_wrong_shapes():
    with pytest.raises(ValueError, match="3 columns need 3 rows, not 2"):
        table(2, 3, 1) @ table(2, 3, 2)


def test_one_changes_nothing():
    one = Array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    a = table(3, 3, 1)
    assert a @ one == one @ a == a


@pytest.mark.parametrize("seed", range(20))
def test_brackets_do_not_matter(seed):
    a, b, c = table(2, 3, seed), table(3, 4, seed + 100), table(4, 2, seed + 200)
    assert (a @ b) @ c == a @ (b @ c)


def test_transpose_turns_the_order():
    a, b = table(2, 3, 1), table(3, 4, 2)
    assert (a @ b).T == b.T @ a.T


def test_order_matters():
    a, b = table(3, 3, 1), table(3, 3, 2)
    assert a @ b != b @ a


@pytest.mark.parametrize("seed", range(20))
def test_same_as_numpy(seed):
    a, b = table(5, 7, seed), table(7, 3, seed + 100)
    real = np.array(a.tolist()) @ np.array(b.tolist())
    assert (a @ b).tolist() == real.tolist()
