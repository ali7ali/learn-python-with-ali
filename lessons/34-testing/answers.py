"""Lesson 34: answers to the tasks. Try first. Run: uv run pytest answers.py"""

import pytest


def clean(text):
    """Return a text in small letters, with single spaces."""
    return " ".join(text.lower().split())


# Task 1: a normal case
def test_clean():
    assert clean("The  CAT") == "the cat"


# Task 2: edge cases
@pytest.mark.parametrize(
    ("text", "expected"), [("", ""), ("   ", ""), ("a", "a"), (" a\n b ", "a b")]
)
def test_clean_edge_cases(text, expected):
    assert clean(text) == expected


# Task 3: the error
def test_clean_needs_a_string():
    with pytest.raises(AttributeError):
        clean(42)
