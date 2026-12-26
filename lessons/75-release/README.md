# runlog

A small experiment tracker. Settings and results go into one SQLite file on your own computer.

## Install

```console
$ uv add runlog-1.0.0-py3-none-any.whl          # the tracker, no other packages
$ uv add "runlog-1.0.0-py3-none-any.whl[web]"   # with the web page
```

You find the file on the release page of this repository.

## Track an experiment

```python
from runlog import Tracker

tracker = Tracker("runs.db")
with tracker.run("small", {"rate": 0.1}) as run:
    for step in range(1, 11):
        run.log(step, loss=1 / step)
tracker.close()
```

A run is `running`, then `done`. If your program stops with an error, the run is `failed`.

## Look at the runs

```console
$ runlog list
$ runlog show 1
$ runlog best loss --lowest
$ runlog web
```

The web page is only for your own computer: it has no password.

## Work on runlog

```console
$ uv sync --all-extras
$ uv run pytest
```
