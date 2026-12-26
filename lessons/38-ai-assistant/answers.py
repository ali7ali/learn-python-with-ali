"""Lesson 38: answers to the tasks. Try first. Run: uv run pytest answers.py"""

import pytest


# Task 1 and 2: the tests came first, then the function
def split_sentences(text):
    """Cut a text after . ! and ? and remove the spaces around."""
    sentences, current = [], ""
    for character in text:
        current += character
        if character in ".!?":
            sentences.append(current.strip())
            current = ""
    if current.strip():
        sentences.append(current.strip())
    return sentences


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hi. You?", ["Hi.", "You?"]),
        ("No end", ["No end"]),
        ("", []),
        ("Wait! Go. ", ["Wait!", "Go."]),
    ],
)
def test_split_sentences(text, expected):
    assert split_sentences(text) == expected


def test_nothing_is_lost():
    text = "One. Two! Three? Four"
    assert " ".join(split_sentences(text)) == text


# Task 3: a case that this function gets wrong. Now you know its limit.
def test_known_limit():
    assert split_sentences("Pi is 3.14.") == ["Pi is 3.", "14."]
