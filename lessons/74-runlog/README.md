# runlog

A small experiment tracker. Settings and results go into one SQLite file.

```python
from runlog import Tracker

tracker = Tracker("runs.db")
with tracker.run("small", {"rate": 0.1}) as run:
    for step in range(1, 11):
        run.log(step, loss=1 / step)
```

```console
$ runlog list
$ runlog show 1
$ runlog best loss --lowest
```
