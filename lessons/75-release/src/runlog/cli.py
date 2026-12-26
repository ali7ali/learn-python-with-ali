"""The command line: runlog list, runlog show 3, runlog best accuracy"""

import argparse
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from runlog.store import Store


def list_runs(store: Store) -> None:
    for info in store.runs():
        settings = " ".join(f"{name}={value}" for name, value in info.settings.items())
        print(f"{info.id:3}  {info.status:8} {info.name:12} {settings}")


def show(store: Store, run_id: int) -> None:
    info = store.run(run_id)
    print(f"{info.name}, {info.status}")
    for name, value in info.settings.items():
        print(f"  {name} = {value}")
    for name, values in store.results(run_id).items():
        print(f"  {name}: {len(values)} values, last {values[-1][1]:.4g}")


def best(store: Store, name: str, lowest: bool) -> None:
    info, value = store.best(name, lowest)
    print(f"run {info.id} ({info.name}): {name} {value:.4g}")


def web(path: Path, port: int) -> None:
    try:
        import uvicorn

        from runlog.web import make_app
    except ImportError as error:
        raise SystemExit("the web page needs more packages: uv add 'runlog[web]'") from error
    uvicorn.run(make_app(path), host="127.0.0.1", port=port)


def installed_version() -> str:
    try:
        return version("runlog")
    except PackageNotFoundError:
        return "not installed"


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="runlog", description="A small experiment tracker.")
    parser.add_argument("--version", action="version", version=installed_version())
    parser.add_argument("--db", type=Path, default=Path("runs.db"), help="the file with the runs")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="all runs")
    command = commands.add_parser("show", help="one run")
    command.add_argument("run_id", type=int)
    command = commands.add_parser("best", help="the best finished run")
    command.add_argument("name", help="the name of a result, like accuracy")
    command.add_argument("--lowest", action="store_true", help="small is good, like for a loss")
    command = commands.add_parser("web", help="show all runs on a web page")
    command.add_argument("--port", type=int, default=8000)
    return parser


def main(arguments: list[str] | None = None) -> None:
    parser = make_parser()
    options = parser.parse_args(arguments)
    if not options.db.exists():
        parser.error(f"{options.db} does not exist")
    store = Store(options.db)
    try:
        match options.command:
            case "list":
                list_runs(store)
            case "show":
                show(store, options.run_id)
            case "best":
                best(store, options.name, options.lowest)
            case "web":
                web(options.db, options.port)
    except KeyError as error:
        parser.error(error.args[0])
    finally:
        store.close()
