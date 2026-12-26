import pytest

from runlog import Tracker
from runlog.cli import main


@pytest.fixture
def db(tmp_path):
    path = tmp_path / "runs.db"
    tracker = Tracker(path)
    for rate in [0.1, 0.5]:
        with tracker.run("try", {"rate": rate}) as run:
            run.log(1, accuracy=1 - rate)
    tracker.close()
    return path


def test_list(db, capsys):
    main(["--db", str(db), "list"])
    assert "rate=0.1" in capsys.readouterr().out


def test_show(db, capsys):
    main(["--db", str(db), "show", "2"])
    assert "accuracy: 1 values, last 0.5" in capsys.readouterr().out


def test_best(db, capsys):
    main(["--db", str(db), "best", "accuracy"])
    assert capsys.readouterr().out == "run 1 (try): accuracy 0.9\n"


@pytest.mark.parametrize("command", [["show", "9"], ["best", "loss"]])
def test_errors(db, capsys, command):
    with pytest.raises(SystemExit) as stop:
        main(["--db", str(db), *command])
    assert stop.value.code == 2
    assert "no" in capsys.readouterr().err


def test_no_file(tmp_path):
    with pytest.raises(SystemExit):
        main(["--db", str(tmp_path / "missing.db"), "list"])
    assert not (tmp_path / "missing.db").exists()
