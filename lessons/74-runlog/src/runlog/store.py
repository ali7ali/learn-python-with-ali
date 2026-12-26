"""Everything that touches the database."""

import json
import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

TABLES = """
CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    settings TEXT NOT NULL,
    status TEXT NOT NULL,
    started TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS results (
    run_id INTEGER NOT NULL REFERENCES runs(id),
    step INTEGER NOT NULL,
    name TEXT NOT NULL,
    value REAL NOT NULL
);
"""


@dataclass(frozen=True)
class RunInfo:
    id: int
    name: str
    settings: dict
    status: str
    started: str


class Store:
    def __init__(self, path: str | Path) -> None:
        self.db = sqlite3.connect(path)
        self.db.executescript(TABLES)

    def close(self) -> None:
        self.db.close()

    def add_run(self, name: str, settings: dict) -> int:
        started = datetime.now(UTC).isoformat(timespec="seconds")
        with self.db:
            cursor = self.db.execute(
                "INSERT INTO runs (name, settings, status, started) VALUES (?, ?, ?, ?)",
                (name, json.dumps(settings), "running", started),
            )
        return cursor.lastrowid

    def set_status(self, run_id: int, status: str) -> None:
        with self.db:
            self.db.execute("UPDATE runs SET status = ? WHERE id = ?", (status, run_id))

    def add_results(self, run_id: int, step: int, values: dict[str, float]) -> None:
        rows = [(run_id, step, name, float(value)) for name, value in values.items()]
        with self.db:
            self.db.executemany("INSERT INTO results VALUES (?, ?, ?, ?)", rows)

    def runs(self) -> list[RunInfo]:
        rows = self.db.execute("SELECT id, name, settings, status, started FROM runs ORDER BY id")
        return [RunInfo(id, name, json.loads(s), status, t) for id, name, s, status, t in rows]

    def run(self, run_id: int) -> RunInfo:
        for info in self.runs():
            if info.id == run_id:
                return info
        raise KeyError(f"there is no run {run_id}")

    def results(self, run_id: int) -> dict[str, list[tuple[int, float]]]:
        """{"loss": [(1, 0.9), (2, 0.7)], ...}"""
        rows = self.db.execute(
            "SELECT name, step, value FROM results WHERE run_id = ? ORDER BY step", (run_id,)
        )
        found: dict[str, list[tuple[int, float]]] = {}
        for name, step, value in rows:
            found.setdefault(name, []).append((step, value))
        return found

    def best(self, name: str, lowest: bool = False) -> tuple[RunInfo, float]:
        """The finished run with the best last value."""
        found = []
        for info in self.runs():
            values = self.results(info.id).get(name)
            if info.status == "done" and values:
                found.append((info, values[-1][1]))
        if not found:
            raise KeyError(f"no finished run has a result named {name!r}")
        pick = min if lowest else max
        return pick(found, key=lambda pair: pair[1])
