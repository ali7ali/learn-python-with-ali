"""Charts of the results."""

from io import BytesIO

from matplotlib.figure import Figure

from runlog.store import Store


def chart(store: Store, name: str) -> bytes:
    """One line for every run that has this result, as a PNG picture."""
    figure = Figure(figsize=(8, 4.5), dpi=120, layout="constrained")
    axes = figure.subplots()
    for info in store.runs():
        values = store.results(info.id).get(name)
        if values:
            steps, numbers = zip(*values, strict=True)
            axes.plot(steps, numbers, marker=".", label=f"{info.id} {info.name}")
    if not axes.lines:
        raise KeyError(f"no run has a result named {name!r}")
    axes.set(xlabel="step", ylabel=name)
    axes.grid(alpha=0.3)
    axes.legend()
    picture = BytesIO()
    figure.savefig(picture, format="png")
    return picture.getvalue()
