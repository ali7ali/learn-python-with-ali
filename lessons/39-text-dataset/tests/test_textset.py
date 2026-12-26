"""Tests for our tool. Run in the project folder: uv run pytest"""

import json

import pytest
from textset.clean import clean, paragraphs
from textset.cli import main
from textset.dataset import split, unique


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Too   many\n spaces", "Too many spaces"),
        ("A <b>bold</b> word", "A bold word"),
        ("Write to sara@example.com now", "Write to <EMAIL> now"),
        ("", ""),
    ],
)
def test_clean(raw, expected):
    assert clean(raw) == expected


def test_short_paragraphs_are_removed():
    assert paragraphs("Menu\n\nThis one is long enough.") == ["This one is long enough."]


def test_signs_are_not_words():
    assert paragraphs("Home | Books | Contact") == []


def test_unique_keeps_the_order():
    assert unique(["B b", "A a", "b B", "A a"]) == ["B b", "A a"]


def test_no_text_is_in_both_parts():
    texts = [f"text number {number}" for number in range(1000)]
    train, test = split(texts, 20)
    assert not set(train) & set(test)
    assert len(train) + len(test) == 1000
    assert len(test) == pytest.approx(200, abs=40)


def test_the_whole_tool(tmp_path):
    raw = tmp_path / "raw"
    raw.mkdir()
    (raw / "a.txt").write_text("One text with five words.\n\nMenu", encoding="utf-8")
    (raw / "b.txt").write_text("ONE text with five words.", encoding="utf-8")
    (raw / "c.txt").write_bytes("café and tea and more".encode("cp1252"))

    assert main([str(raw), str(tmp_path / "out")]) == 0

    stats = json.loads((tmp_path / "out" / "stats.json").read_text(encoding="utf-8"))
    assert stats["paragraphs"] == 2
    assert stats["duplicates"] == 1
    assert stats["train"] + stats["test"] == 1


def test_missing_folder(tmp_path):
    assert main([str(tmp_path / "nothing"), str(tmp_path / "out")]) == 1
