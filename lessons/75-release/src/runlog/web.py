"""A small web page with all runs."""

from contextlib import closing
from html import escape
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import HTMLResponse

from runlog.charts import chart
from runlog.store import RunInfo, Store

PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>runlog</title>
<style>
  body {{ font: 18px system-ui; max-width: 60rem; margin: 2rem auto; padding: 0 1rem; }}
  td, th {{ text-align: left; padding: 0.4rem 1.2rem 0.4rem 0; border-bottom: 1px solid #ddd; }}
  img {{ max-width: 100%; }}
</style>
<h1>runlog</h1>
<table>
<tr><th>run</th><th>name</th><th>status</th><th>settings</th></tr>
{rows}
</table>
{pictures}
</html>"""


def row(info: RunInfo) -> str:
    settings = " ".join(f"{name}={value}" for name, value in info.settings.items())
    cells = [str(info.id), info.name, info.status, settings]
    return "<tr>" + "".join(f"<td>{escape(cell)}</td>" for cell in cells) + "</tr>"


def make_app(path: Path) -> FastAPI:
    app = FastAPI(title="runlog")

    @app.get("/", response_class=HTMLResponse)
    def page() -> str:
        with closing(Store(path)) as store:
            runs = store.runs()
            names = sorted({name for info in runs for name in store.results(info.id)})
        pictures = [f'<h2>{escape(n)}</h2><img src="/chart/{escape(n)}.png">' for n in names]
        return PAGE.format(rows="\n".join(map(row, runs)), pictures="\n".join(pictures))

    @app.get("/chart/{name}.png")
    def picture(name: str) -> Response:
        with closing(Store(path)) as store:
            try:
                return Response(chart(store, name), media_type="image/png")
            except KeyError as error:
                raise HTTPException(404, error.args[0]) from error

    @app.get("/api/runs")
    def runs() -> list[RunInfo]:
        with closing(Store(path)) as store:
            return store.runs()

    return app
