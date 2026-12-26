"""Checks that the results shown in lesson 02 are real."""

import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def test_where_shows_the_current_folder(tmp_path):
    folder = tmp_path / "practice"
    folder.mkdir()
    result = subprocess.run(
        [sys.executable, HERE / "where.py"], cwd=folder, capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == "I run in: practice"


@pytest.mark.skipif(sys.platform == "win32", reason="Windows sends Ctrl + C in another way")
def test_endless_program_stops_with_ctrl_c():
    program = subprocess.Popen(
        [sys.executable, "-u", HERE / "endless.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    time.sleep(1.5)
    program.send_signal(signal.SIGINT)
    output, error = program.communicate(timeout=10)
    assert output.startswith("Step 1\nStep 2")
    assert error.strip().endswith("KeyboardInterrupt")
