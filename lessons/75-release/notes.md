## 1. A chart without a window

```python
figure = Figure(figsize=(8, 4.5), dpi=120, layout="constrained")
axes = figure.subplots()
...
picture = BytesIO()  # a file that exists only in memory
figure.savefig(picture, format="png")
```

In a server, make a `Figure` directly, without `pyplot`.

## 2. The web page

| Address | Answer |
| --- | --- |
| `/` | the page, HTML |
| `/chart/loss.png` | a picture |
| `/api/runs` | JSON, for other programs |

Every request opens its own `Store`, because FastAPI uses several threads.

## 3. Text from outside is only text

```python
from html import escape

escape("<b>small</b>")  # the browser shows it, and does not run it
```

## 4. Optional parts

```toml
dependencies = []

[project.optional-dependencies]
web = ["fastapi>=0.168", "uvicorn>=0.58", "matplotlib>=3.10"]
```

Without the web part, runlog needs nothing but Python.

## 5. The papers

- `README.md`: what is it, how to install it, the smallest example, the limits.
- `CHANGELOG.md`: what is new, what was repaired, what breaks. For every version.

## 6. The release

```console
$ uv run pytest
$ git tag v1.0.0
$ git push origin main v1.0.0
```

Copy `github/tests.yml` and `github/release.yml` to `.github/workflows/` in your own repository. The tag starts the release: test, build, publish.

## 7. The course is finished

You can now read formulas, use arrays and tensors, write tested programs, read a model, and publish a tool. Next stop: **Learn AI with Ali: Build AI from Scratch**.
