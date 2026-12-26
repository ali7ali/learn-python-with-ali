"""Lesson 43: answers to the tasks. Try first."""

import math
from abc import ABC, abstractmethod


# Task 1: a child with super()
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} says ..."


class Dog(Animal):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def speak(self):
        return super().speak() + " woof"


print(Dog("Rex", 3).speak(), Dog("Rex", 3).age)


# Task 2: a rule for every activation function
class Activation(ABC):
    @abstractmethod
    def __call__(self, x): ...


class ReLU(Activation):
    def __call__(self, x):
        return max(0, x)


class Sigmoid(Activation):
    def __call__(self, x):
        return 1 / (1 + math.exp(-x))


for activation in [ReLU(), Sigmoid()]:
    print(type(activation).__name__, round(activation(-2), 2), activation(0))


# Task 3: has a, not is a
class History:
    """It has a list, but it is not a list. So nobody can delete a loss by accident."""

    def __init__(self):
        self._losses = []

    def add(self, loss):
        self._losses.append(loss)

    def best(self):
        return min(self._losses)


history = History()
for loss in [0.9, 0.4, 0.6]:
    history.add(loss)
print(history.best())
