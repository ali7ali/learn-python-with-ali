"""Lesson 42: a common mistake. __setattr__ calls itself, again and again."""


class Endless:
    def __setattr__(self, name, value):
        self.name = value


try:
    Endless().loss = 1
except RecursionError as error:
    print("RecursionError:", error)
