"""Lesson 44: dataclasses, enums and protocols. Run: uv run lesson.py"""

from dataclasses import FrozenInstanceError, asdict, dataclass, field, replace
from enum import StrEnum


# Step 1: Python writes the code
@dataclass
class Point:
    x: int
    y: int


print(Point(1, 2), Point(1, 2) == Point(1, 2))


# Step 2: default values
@dataclass
class Run:
    name: str
    epochs: int = 10
    losses: list[float] = field(default_factory=list)


a = Run("first")
b = Run("second", epochs=3)
a.losses.append(0.9)
print(a)
print(b)

try:

    @dataclass
    class Broken:
        losses: list[float] = []  # noqa: RUF008

except ValueError as error:
    print("ValueError:", error)


# Step 3 and 4: fixed, and checked
@dataclass(frozen=True)
class Config:
    layers: int = 2
    width: int = 128
    heads: int = 4
    lr: float = 0.001

    def __post_init__(self):
        if self.width % self.heads != 0:
            raise ValueError(f"width {self.width} can't be split into {self.heads} heads")


config = Config()
try:
    config.lr = 0.1
except FrozenInstanceError as error:
    print("FrozenInstanceError:", error)
print(replace(config, lr=0.1))
print(Config(layers="two"))
try:
    Config(width=100, heads=3)
except ValueError as error:
    print("ValueError:", error)
print(asdict(config))


# Step 5: only these three
class Split(StrEnum):
    TRAIN = "train"
    VALID = "valid"
    TEST = "test"


print(Split.TRAIN == "train", Split("test").name, [split.value for split in Split])
try:
    Split("trian")
except ValueError as error:
    print("ValueError:", error)
