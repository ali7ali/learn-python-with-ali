import pytest

from runlog.store import Store


@pytest.fixture
def store():
    store = Store(":memory:")
    yield store
    store.close()


def test_settings_come_back(store):
    run_id = store.add_run("small", {"rate": 0.1, "scale": True})
    assert store.run(run_id).settings == {"rate": 0.1, "scale": True}


def test_results_are_in_order(store):
    run_id = store.add_run("small", {})
    store.add_results(run_id, 2, {"loss": 0.5})
    store.add_results(run_id, 1, {"loss": 0.9})
    assert store.results(run_id) == {"loss": [(1, 0.9), (2, 0.5)]}


def test_best_ignores_failed_runs(store):
    for accuracy, status in [(0.7, "done"), (0.9, "failed"), (0.8, "done")]:
        run_id = store.add_run("try", {})
        store.add_results(run_id, 1, {"accuracy": accuracy})
        store.set_status(run_id, status)
    assert store.best("accuracy")[1] == 0.8
    assert store.best("accuracy", lowest=True)[1] == 0.7


def test_unknown_run(store):
    with pytest.raises(KeyError, match="no run 5"):
        store.run(5)
