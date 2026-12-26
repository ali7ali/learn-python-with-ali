"""Checks that the results and the errors shown in lesson 06 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(*arguments, typed: str = "") -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *arguments],
        cwd=HERE,
        input=typed,
        capture_output=True,
        text=True,
        check=False,
    )


def last_error(code: str, typed: str = "") -> str:
    return run("-c", code, typed=typed).stderr.splitlines()[-1]


def test_batches():
    assert run("batches.py", typed="640\n").stdout == "How many images? Full batches: 20\n"
    error = run("batches.py", typed="ten\n").stderr.splitlines()[-1]
    assert error == "ValueError: invalid literal for int() with base 10: 'ten'"


def test_dice_traceback():
    lines = run("dice.py").stderr.splitlines()
    assert lines[0] == "Traceback (most recent call last):"
    assert "dice.py" in lines[1] and "line 7" in lines[1]
    assert any("random.py" in line for line in lines[2:])
    # Python 3.12 and 3.13 say randrange(10, 2)
    assert lines[-1].startswith("ValueError: empty range in rand")


def test_logic_error():
    assert run("average.py").stdout == "Average: 130.0\n"


def test_messages_on_screen():
    assert (
        last_error('images = input("How many images? ")\nprint(images / 32)', "640\n")
        == "TypeError: unsupported operand type(s) for /: 'str' and 'int'"
    )
    assert last_error('print("Loss:", 0.5') == "SyntaxError: '(' was never closed"
    assert last_error("print(45 / 0)") == "ZeroDivisionError: division by zero"


def test_syntax_error_stops_before_the_first_line():
    result = run("-c", 'print("Start")\nprint("Loss:", 0.5')
    assert result.stdout == ""


def test_runtime_error_stops_in_the_middle():
    result = run("-c", 'print("Start")\nprint(45 / 0)\nprint("End")')
    assert result.stdout == "Start\n"


def test_answers():
    result = run("answers.py", typed="2\n")
    assert result.stdout.splitlines() == [
        "How many years? Days: 730",
        "Accuracy: 0.9",
        "Average: 90.0",
    ]
