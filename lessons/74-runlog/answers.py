"""Lesson 74: answers to the tasks. Try first. Run example.py before."""

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from runlog.store import RunInfo, Store

HERE = Path(__file__).parent


# Task 1: only the runs with one status
def with_status(store: Store, status: str) -> list[RunInfo]:
    return [info for info in store.runs() if info.status == status]


# Task 2: which settings are different in two runs?
def difference(first: RunInfo, second: RunInfo) -> dict[str, tuple]:
    names = first.settings.keys() | second.settings.keys()
    pairs = {n: (first.settings.get(n), second.settings.get(n)) for n in sorted(names)}
    return {name: pair for name, pair in pairs.items() if pair[0] != pair[1]}


# Task 3: all results of one run in a CSV file
def export(store: Store, run_id: int, path: Path) -> int:
    rows = [
        (step, name, value)
        for name, values in store.results(run_id).items()
        for step, value in values
    ]
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["step", "name", "value"])
        writer.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    store = Store(HERE / "out" / "runs.db")
    print([info.name for info in with_status(store, "failed")])
    print(difference(store.run(1), store.run(2)))
    print(export(store, 3, HERE / "out" / "run3.csv"), "rows")
    store.close()
