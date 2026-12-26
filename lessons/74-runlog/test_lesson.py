"""Checks that the results shown in lesson 74 are real."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run(name: str, *arguments: str) -> str:
    result = subprocess.run(
        [sys.executable, "-X", "utf8", HERE / name, *arguments],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout


def test_example():
    assert run("example.py").splitlines() == [
        "the last run stopped: could not convert string to float: 'fast'",
    ]


def test_answers():
    run("example.py")
    assert run("answers.py").splitlines() == ["['broken']", "{'rate': (0.01, 0.1)}", "40 rows"]


def test_commands_of_the_lesson():
    run("example.py")

    def command(*arguments: str) -> list[str]:
        code = "import sys; sys.path.insert(0, 'src'); from runlog.cli import main; main()"
        full = [sys.executable, "-c", code, "--db", "out/runs.db", *arguments]
        result = subprocess.run(full, cwd=HERE, capture_output=True, text=True, check=True)
        return result.stdout.splitlines()

    assert command("best", "loss", "--lowest") == ["run 3 (line): loss 0.009934"]
    assert command("show", "3")[-1] == "  loss: 40 values, last 0.009934"
    assert [line.split()[1] for line in command("list")] == ["done"] * 3 + ["failed"]


def test_its_own_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider"],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert "13 passed" in result.stdout
