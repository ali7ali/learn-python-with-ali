import pytest

from penguin_rule import guess


@pytest.mark.parametrize(
    ("length", "depth", "species"),
    [(38, 18, "Adelie"), (47.5, 15, "Gentoo"), (49, 18.5, "Chinstrap"), (43, 17, "Chinstrap")],
)
def test_guess(length, depth, species):
    assert guess(length, depth) == species


def test_wrong_size():
    with pytest.raises(ValueError, match="larger than 0"):
        guess(-1, 18)
