"""Lesson 75: answers to the tasks. Try first. Run example.py before."""

import sys
from contextlib import closing
from io import BytesIO
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient
from matplotlib.figure import Figure

sys.path.insert(0, str(Path(__file__).parent / "src"))
from runlog.store import RunInfo, Store

DB = Path(__file__).parent / "out" / "runs.db"


# Task 1: a logarithmic axis
def log_chart(store: Store, name: str) -> bytes:
    figure = Figure(figsize=(8, 4.5), dpi=120, layout="constrained")
    axes = figure.subplots()
    for info in store.runs():
        values = store.results(info.id).get(name)
        if values:
            steps, numbers = zip(*values, strict=True)
            axes.plot(steps, numbers, label=info.name)
    axes.set_yscale("log")
    axes.set(xlabel="step", ylabel=name)
    axes.legend()
    picture = BytesIO()
    figure.savefig(picture, format="png")
    return picture.getvalue()


# Task 2: /api/runs?status=done
app = FastAPI()


@app.get("/api/runs")
def runs(status: str | None = None) -> list[RunInfo]:
    with closing(Store(DB)) as store:
        return [info for info in store.runs() if status is None or info.status == status]


if __name__ == "__main__":
    with closing(Store(DB)) as store:
        (DB.parent / "log.png").write_bytes(log_chart(store, "loss"))
    client = TestClient(app)
    for address in ["/api/runs", "/api/runs?status=done", "/api/runs?status=failed"]:
        print(address, len(client.get(address).json()))
