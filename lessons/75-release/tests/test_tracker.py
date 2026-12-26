import pytest

from runlog import Tracker


@pytest.fixture
def tracker(tmp_path):
    tracker = Tracker(tmp_path / "runs.db")
    yield tracker
    tracker.close()


def test_done(tracker):
    with tracker.run("good", {}) as run:
        assert tracker.store.run(run.id).status == "running"
        run.log(1, loss=0.5, accuracy=0.8)
    assert tracker.store.run(run.id).status == "done"
    assert set(tracker.store.results(run.id)) == {"loss", "accuracy"}


def test_failed(tracker):
    with pytest.raises(ZeroDivisionError), tracker.run("bad", {}) as run:
        run.log(1, loss=1 / 0)
    assert tracker.store.run(run.id).status == "failed"


def test_still_there_after_closing(tmp_path):
    first = Tracker(tmp_path / "a.db")
    with first.run("small", {"rate": 0.1}):
        pass
    first.close()
    second = Tracker(tmp_path / "a.db")
    assert second.store.runs()[0].name == "small"
    second.close()
