## 1. First the dream, then the code

```python
tracker = Tracker("runs.db")
with tracker.run("line", {"rate": 0.1, "steps": 40}) as run:
    for step in range(1, 41):
        ...
        run.log(step, loss=loss)
```

## 2. Three files, three jobs

| File | Job |
| --- | --- |
| `store.py` | all the SQL. The only one that opens the database |
| `tracker.py` | `Tracker` and `Run`, for your programs |
| `cli.py` | the commands for the terminal |

## 3. Two tables

- `runs`: id, name, settings (as JSON), status, started
- `results`: run_id, step, name, value. One row for each number

## 4. with: done or failed

```python
def __exit__(self, kind, error, trace):
    self.store.set_status(self.id, "done" if kind is None else "failed")
```

We return nothing, so the error is not hidden.

## 5. The commands

```console
$ uv run runlog --db out/runs.db list
$ uv run runlog --db out/runs.db show 3
$ uv run runlog --db out/runs.db best loss --lowest
```

Run `example.py` first. It tracks four runs, and the last one fails on purpose.

## 6. Tests

| Part | Help from pytest and SQLite |
| --- | --- |
| Store | `Store(":memory:")`, a database without a file |
| Tracker | `tmp_path`, a new empty folder |
| Command line | `capsys` catches the printed text |
