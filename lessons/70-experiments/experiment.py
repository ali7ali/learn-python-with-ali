"""One experiment: guess the species of a penguin from its nearest neighbors."""

import hashlib
import json
import platform
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
DATA = HERE / "data" / "penguins.csv"
COLUMNS = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]


@dataclass(frozen=True)
class Settings:
    neighbors: int = 5
    scale: bool = False
    test_part: float = 0.3
    seed: int | None = 0


def run(settings: Settings) -> float:
    """Return the part of the test penguins that we guess right."""
    table = pd.read_csv(DATA).dropna(subset=COLUMNS)
    x, y = table[COLUMNS].to_numpy(), table["species"].to_numpy()
    rng = np.random.default_rng(settings.seed)
    order = rng.permutation(len(x))
    size = int(len(x) * settings.test_part)
    test, known = order[:size], order[size:]
    if settings.scale:
        x = (x - x[known].mean(axis=0)) / x[known].std(axis=0)
    distance = ((x[test][:, None] - x[known]) ** 2).sum(axis=2)
    nearest = distance.argsort(axis=1)[:, : settings.neighbors]
    guesses = [pd.Series(names).mode()[0] for names in y[known][nearest]]
    return float((np.array(guesses) == y[test]).mean())


def save(settings: Settings, accuracy: float, path: Path) -> None:
    """Add one line with everything that we need to repeat the run."""
    line = {
        **asdict(settings),
        "accuracy": round(accuracy, 4),
        "time": datetime.now(UTC).isoformat(timespec="seconds"),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "data": hashlib.sha256(DATA.read_bytes()).hexdigest()[:12],
    }
    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(line) + "\n")
