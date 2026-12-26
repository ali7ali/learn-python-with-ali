"""Checks that the Git commands shown in lesson 36 work."""

import shutil
import subprocess

import pytest


@pytest.mark.skipif(shutil.which("git") is None, reason="Git is not installed")
def test_git(tmp_path):
    def git(*arguments):
        who = ["-c", "user.name=Sara", "-c", "user.email=sara@example.com"]
        result = subprocess.run(
            ["git", *who, *arguments], cwd=tmp_path, capture_output=True, text=True, check=False
        )
        return result.stdout + result.stderr

    train = tmp_path / "train.py"
    git("init", "-b", "main")
    (tmp_path / ".env").write_text("API_KEY=secret\n")
    train.write_text('print("hello")\n')
    (tmp_path / ".gitignore").write_text(".env\ndata/\n")
    assert git("status", "-s").splitlines() == ["?? .gitignore", "?? train.py"]

    git("add", ".")
    assert "2 files changed" in git("commit", "-m", "Add the first training script")
    train.write_text('print("hello")\nprint("epoch 1")\n')
    assert '+print("epoch 1")' in git("diff")
    git("commit", "-am", "Print the epoch")

    git("switch", "-c", "lower-lr")
    train.write_text(train.read_text() + "lr = 0.01\n")
    git("commit", "-am", "Use a lower learning rate")
    git("switch", "main")
    assert "lr" not in train.read_text()
    assert "Fast-forward" in git("merge", "lower-lr")

    git("switch", "-c", "try-high")
    train.write_text(train.read_text().replace("0.01", "0.1"))
    git("commit", "-am", "Try 0.1")
    git("switch", "main")
    train.write_text(train.read_text().replace("0.01", "0.001"))
    git("commit", "-am", "Try 0.001")
    assert "CONFLICT (content): Merge conflict in train.py" in git("merge", "try-high")
    assert "<<<<<<< HEAD" in train.read_text()
