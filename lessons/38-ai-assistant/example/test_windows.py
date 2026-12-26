"""Our tests. We wrote them before we asked. Run in this folder: uv run pytest"""

import pytest
from windows import windows


def test_even():
    assert windows([1, 2, 3, 4], size=2, step=2) == [[1, 2], [3, 4]]


def test_nothing_is_lost():
    assert windows([1, 2, 3, 4, 5], size=2, step=2) == [[1, 2], [3, 4], [5]]


def test_empty():
    assert windows([], size=2, step=2) == []


def test_step_zero():
    with pytest.raises(ValueError, match="step"):
        windows([1, 2], size=2, step=0)
