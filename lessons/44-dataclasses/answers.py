"""Lesson 44: answers to the tasks. Try first."""

import json
from dataclasses import asdict, dataclass
from enum import StrEnum
from typing import Protocol


# Task 1: a book
@dataclass
class Book:
    title: str
    pages: int = 100


print(Book("Python"), Book("Python") == Book("Python", 100))


# Task 2: a config that checks itself, and can be saved
class Optimizer(StrEnum):
    SGD = "sgd"
    ADAM = "adam"


@dataclass(frozen=True)
class Config:
    lr: float
    optimizer: Optimizer = Optimizer.ADAM

    def __post_init__(self):
        if self.lr <= 0:
            raise ValueError(f"lr must be positive, not {self.lr}")


text = json.dumps(asdict(Config(0.01)))
print(text)
values = json.loads(text)
print(Config(values["lr"], Optimizer(values["optimizer"])) == Config(0.01))


# Task 3: everything that can speak
class Speaker(Protocol):
    def speak(self) -> str: ...


class Dog:
    def speak(self) -> str:
        return "woof"


class Robot:
    def speak(self) -> str:
        return "beep"


def talk(speakers: list[Speaker]) -> str:
    return " ".join(speaker.speak() for speaker in speakers)


print(talk([Dog(), Robot()]))
