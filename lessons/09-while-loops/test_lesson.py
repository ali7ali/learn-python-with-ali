"""Checks that the results shown in lesson 09 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, typed: str = "") -> str:
    return subprocess.run(
        [sys.executable, HERE / name], input=typed, capture_output=True, text=True, check=True
    ).stdout


def test_lesson():
    assert run("lesson.py").splitlines() == ["Steps: 4 Loss: 0.0625", "Hello!", "a", "b", "c"]


def test_ask_repeats_until_a_number_comes():
    output = run("ask.py", "ten\n\n640\n")
    assert output.count("Please type a whole number.") == 2
    assert output.endswith("Full batches: 20\n")


def test_chatbot_stops_at_the_stop_token():
    assert run("chatbot.py").splitlines() == ["I am a tiny chatbot.", "Tokens: 20"]


def test_answers():
    start = ["Rounds: 10 Number: 1024", "3", "2", "1", "deeplearning"]
    good = run("answers.py", "x\npython\n").splitlines()
    assert good[:5] == start and good[5].endswith("Welcome!")
    bad = run("answers.py", "x\nx\nx\n")
    assert bad.endswith("Too many tries\n")


def test_wrong_condition_on_screen():
    # steps goes 0, 2, 4, 6 and never hits 5
    steps, rounds = 0, 0
    while steps != 5 and rounds < 1000:
        steps += 2
        rounds += 1
    assert rounds == 1000
