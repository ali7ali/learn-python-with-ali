"""What people use in their own programs."""

from pathlib import Path
from types import TracebackType
from typing import Self

from runlog.store import Store


class Run:
    """One experiment. Use it with "with"."""

    def __init__(self, store: Store, name: str, settings: dict) -> None:
        self.store = store
        self.id = store.add_run(name, settings)

    def log(self, step: int, **values: float) -> None:
        self.store.add_results(self.id, step, values)

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        kind: type[BaseException] | None,
        error: BaseException | None,
        trace: TracebackType | None,
    ) -> None:
        self.store.set_status(self.id, "done" if kind is None else "failed")


class Tracker:
    def __init__(self, path: str | Path = "runs.db") -> None:
        self.store = Store(path)

    def run(self, name: str, settings: dict) -> Run:
        return Run(self.store, name, settings)

    def close(self) -> None:
        self.store.close()
