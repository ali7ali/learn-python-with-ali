# Lesson 75: tasks

The answers are in `answers.py`. Run `example.py` first.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Give the chart a logarithmic axis. | `axes.set_yscale("log")` | `out/log.png`: the middle run gets better for the whole time |
| 2. Add a filter to the JSON address: `/api/runs?status=done` | `status: str` or `None` as a normal argument with the value `None` | `3` runs for "done", `0` for "failed" |
| 3. Publish runlog in your own repository, with your own name in the license. | The six steps in this lesson. Start with `git init` in a copy of this folder. | A release page with two files |

## Harder, optional

4. Add a page for one run: `/run/3`, with its settings and its charts.
5. Use runlog in the AI course for your first training. What is missing? Build it, and publish version 1.1.0.
