"""Checks that Project 1 works and that the results in the video are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, typed: str = "") -> str:
    return subprocess.run(
        [sys.executable, HERE / name], input=typed, capture_output=True, text=True, check=True
    ).stdout


def test_game_from_the_video():
    output = run("guess.py", "higher\nlower\nhigher\nyes\n")
    for number in (50, 75, 62, 68):
        assert f"Is it {number}?" in output
    assert output.endswith("Found it! Guesses: 4\n")


def test_unknown_word_does_not_count():
    output = run("guess.py", "maybe\n YES \n")
    assert "Please type yes, higher or lower." in output
    assert output.endswith("Found it! Guesses: 1\n")


def test_smallest_and_biggest_number():
    assert run("guess.py", "lower\n" * 5 + "yes\n").endswith("Guesses: 6\n")
    assert "Is it 100?" in run("guess.py", "higher\n" * 6 + "yes\n")


def test_wrong_answers():
    end = "No number is left. One of the answers was wrong.\n"
    assert run("guess.py", "higher\n" * 7).endswith(end)
    assert run("guess.py", "lower\n" * 6).endswith(end)


def test_never_more_than_seven_guesses():
    assert run("check.py") == "Most guesses: 7\n"


def test_answers():
    assert run("answers.py", "1000\nh\ny\n").endswith("Found it with 2 guesses.\n")
    assert run("answers.py", "100\ny\n").endswith("Lucky! Found it with one guess.\n")
