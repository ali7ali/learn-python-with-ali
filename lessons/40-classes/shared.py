"""Lesson 40, step 5: what belongs to the class, and what belongs to one object?"""


class Shared:
    history = []  # noqa: RUF012

    def add(self, loss):
        self.history.append(loss)


a = Shared()
b = Shared()
a.add(0.9)
print(b.history)


class Run:
    unit = "loss"

    def __init__(self):
        self.history = []

    def add(self, loss):
        self.history.append(loss)


a = Run()
b = Run()
a.add(0.9)
print(a.history, b.history, a.unit, b.unit)
